# Copyright 2022-2026 Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
# *2 INRAE, UMR G-Eau, Montpellier, France
# *3 IRSTEA, France
#
# This file is part of the card Python package (Python port of the
# CARD R package).
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.
#
# card is distributed in the hope that it will be useful, but WITHOUT
# ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
# or FITNESS FOR A PARTICULAR PURPOSE.

"""Port Python de R/threshold.R (apply_threshold, compute_VolDef).

Les index retournés (what='first'/'last' ou fonction) sont 0-based
(R : 1-based), cohérent avec le pipeline is_date d'EXstat_py.
"""

import operator

from .period import _const_date

import numpy as np
import pandas as pd

from .aggregation import _rle_most_frequent, _to_float_array

_WHERE_OPS = {
    "<": operator.lt,
    "<=": operator.le,
    "==": operator.eq,
    ">=": operator.ge,
    ">": operator.gt,
}


def _nanargmax_or_nan(x):
    x = np.asarray(x, dtype=float)
    if np.all(np.isnan(x)):
        return np.nan
    return float(np.nanargmax(x))


def _nanargmin_or_nan(x):
    x = np.asarray(x, dtype=float)
    if np.all(np.isnan(x)):
        return np.nan
    return float(np.nanargmin(x))


# fonctions applicables via what="<nom>" (équivalent R get(what)),
# désignées par leur nom numpy comme dans les fiches YAML
_WHAT_FUNCS = {
    "nanargmax": _nanargmax_or_nan,
    "nanargmin": _nanargmin_or_nan,
}


def _contiguous_periods(ID: np.ndarray) -> list[np.ndarray]:
    """Découpe une liste d'index croissants en runs contigus."""
    if len(ID) == 0:
        return []
    jumps = np.flatnonzero(np.diff(ID) != 1) + 1
    return np.split(ID, jumps)


def apply_threshold(X, lim, where="<=", what="X", select="all",
                    dates=None, period=None, period_start=None, period_end=None):
    """Analyse the episodes where X crosses a threshold.

    An episode is a contiguous run of indices satisfying the condition.

    Parameters
    ----------
    X : array-like
        The series to examine.
    lim : float or array-like
        The threshold, a scalar or a column.
    where : {"<=", "<", ">=", ">"}, default "<="
        Comparison defining an episode.
    what : str, default "X"
        Quantity returned: `"X"` for the values, `"length"` for the
        duration of the episodes, `"first"` or `"last"` for the 0-based
        index of their start or end.
    select : str or float, default "all"
        `"all"` for every episode, `"longest"` or `"shortest"` for one of
        them, or a value: the first episode whose values contain it (the
        episode of the annual maximum, when given that maximum).
    dates : array-like, optional
        Column of dates, aligned on X.
    period : list, optional
        Pair of bounds restricting the analysis.
    period_start, period_end : optional
        The same bounds given separately, often columns constant per series.

    Returns
    -------
    The quantity named by `what`, over the episodes named by `select`.
    When no day is selected, a `"length"` is 0 if X holds at least one
    known value, as climate indices count a year without a wet day
    (climdex.pcic, xclim), and missing otherwise. A position or a value
    does not exist, and is missing.
    """
    X = _to_float_array(X)

    lim_arr = _to_float_array(lim) if np.ndim(lim) > 0 or isinstance(lim, pd.Series) \
        else np.asarray([lim], dtype=np.float64)
    if np.all(np.isnan(lim_arr)):
        return np.nan

    if period_start is not None:
        period = [_const_date(period_start), _const_date(period_end)]
    if dates is not None and period is not None:
        d = pd.to_datetime(pd.Series(dates) if not isinstance(dates, pd.Series)
                           else dates)
        p0, p1 = pd.Timestamp(period[0]), pd.Timestamp(period[1])
        ok = (p0 <= d) & (d <= p1)
        X = X[ok.to_numpy()]

    lim_val = _rle_most_frequent(lim_arr)

    if where not in _WHERE_OPS:
        raise ValueError(f"'where' invalide : {where!r}")
    with np.errstate(invalid="ignore"):
        cond = _WHERE_OPS[where](X, lim_val)
    cond = np.where(np.isnan(X), False, cond)
    ID = np.flatnonzero(cond)

    if isinstance(select, (int, float)) and not isinstance(select, bool):
        select_val = select
        if np.isnan(select_val):
            return np.nan
    elif not isinstance(select, str):
        # vecteur : valeur la plus fréquente (rle) comme en R
        select_val = _rle_most_frequent(_to_float_array(select))
        if np.isnan(select_val):
            return np.nan
    else:
        select_val = None

    if select_val is not None or select in ("longest", "shortest"):
        periods = _contiguous_periods(ID)
        if not periods:
            return _nothing_selected(X, what)

        period_select = None
        if select_val is not None:
            for p in periods:
                if select_val in X[p]:
                    period_select = p
                    break
        elif select == "longest":
            lengths = [len(p) for p in periods]
            period_select = periods[int(np.argmax(lengths))]
        elif select == "shortest":
            lengths = [len(p) for p in periods]
            period_select = periods[int(np.argmin(lengths))]

        if period_select is None:
            return _nothing_selected(X, what)
        return _extract_what(X, period_select, what)

    elif select == "all":
        return _extract_what(X, ID, what)

    raise ValueError(f"'select' invalide : {select!r}")


def _nothing_selected(X: np.ndarray, what: str):
    # Aucun jour retenu : une durée vaut 0 si la case a des données (une
    # année complète sans jour de 50 mm compte 0 jour, et non une lacune),
    # une position n'existe pas. Décidé par Lou le 2026-12-08.
    if what == "length" and not np.all(np.isnan(X)):
        return 0.0
    return np.nan


def _extract_what(X: np.ndarray, idx: np.ndarray, what: str):
    if what == "X":
        return X[idx]
    if len(idx) == 0:
        return _nothing_selected(X, what)
    if what == "length":
        return float(len(idx))
    if what == "last":
        return float(idx[-1])
    if what == "first":
        return float(idx[0])
    # R : period[1] + get(what)(X[period]) - 1  (1-based)
    # Python 0-based : idx[0] + fn_0based(X[idx])
    fn = _WHAT_FUNCS.get(what)
    if fn is None:
        raise ValueError(f"'what' invalide : {what!r}")
    rel = fn(X[idx])
    if np.isnan(rel):
        return np.nan
    return float(idx[0] + rel)


def deficit_volume(Q, threshold):
    """Deficit volume below a threshold, over the longest continuous episode.

    Parameters
    ----------
    Q : array-like
        Discharge series, in m³/s.
    threshold : float or array-like
        The threshold below which the deficit is counted. A column is
        reduced to its most frequent value, as in `apply_threshold`.

    Returns
    -------
    float
        The volume in hm³: over the longest episode where the discharge
        stays at or below the threshold, the sum of what it lacks to reach
        it, threshold minus discharge, multiplied by 86400 and divided by
        10⁶. NaN when there is no such episode.

    Notes
    -----
    The deficit volume is the characteristic of a drought event below a
    threshold (WMO, Manual on Low-flow Estimation and Prediction,
    WMO-No. 1029, 2008, section 8; Tallaksen and van Lanen, 2004). Until
    2026-12, as in the R package, the function summed the discharge that
    flowed during the episode instead (`dev/r-origin.md`).
    """
    lim_arr = _to_float_array(threshold) if np.ndim(threshold) > 0 \
        or isinstance(threshold, pd.Series) \
        else np.asarray([threshold], dtype=np.float64)
    if np.all(np.isnan(lim_arr)):
        return np.nan
    lim = _rle_most_frequent(lim_arr)
    Qdef = apply_threshold(Q, lim=lim, where="<=", what="X",
                           select="longest")
    if np.ndim(Qdef) == 0 and np.isnan(Qdef):
        return np.nan
    return float(np.nansum(lim - Qdef) * 24 * 3600 / 1e6)
