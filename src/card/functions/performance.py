# Copyright 2020      Ivan Horner <ivan.horner@irstea.fr>*3
#           2021      Léonard Santos <leonard.santos@inrae.fr>*1
#           2022-2026 Louis Héraut <louis.heraut@inrae.fr>*1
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

"""Port Python de R/performance.R et R/rat.R (critères de performance
obs/sim : biais, NSE, KGE, STD, RAT)."""

import numpy as np
from scipy import stats

from .aggregation import _to_float_array


def _clean_pair(obs, sim, skipna=True):
    obs = _to_float_array(obs)
    sim = _to_float_array(sim)
    if len(obs) != len(sim):
        raise ValueError("obs et sim doivent avoir la même longueur")
    if skipna:
        ok = ~(np.isnan(obs) | np.isnan(sim))
        obs, sim = obs[ok], sim[ok]
    return obs, sim


def bias(obs, sim, sim_minus_obs=True):
    """Relative bias between a simulation and its observations.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.
    sim_minus_obs : bool, default True
        Direction of the difference.

    Returns
    -------
    float
        `sum(sim - obs) / sum(obs)`, or the reverse direction when
        `sim_minus_obs` is False. Pairs containing a NaN are dropped.
    """
    obs, sim = _clean_pair(obs, sim)
    if sim_minus_obs:
        return np.sum(sim - obs) / np.sum(obs)
    return np.sum(obs - sim) / np.sum(obs)


def NSE(obs, sim):
    """Nash-Sutcliffe efficiency.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.

    Returns
    -------
    float
        1 is perfect, below 0 is worse than the mean of the observations.
        Pairs containing a NaN are dropped.
    """
    obs, sim = _clean_pair(obs, sim)
    return 1 - np.sum((sim - obs) ** 2) / np.sum((obs - np.mean(obs)) ** 2)


def _hsa_log(x, method="inf.na"):
    x = _to_float_array(x).copy()
    if method == "Pushpalatha2012":
        x = x + np.nanmean(x) / 100
    elif isinstance(method, (int, float)):
        x = x + method
    with np.errstate(divide="ignore", invalid="ignore"):
        y = np.log(x)
    if method == "inf.na":
        y[~np.isfinite(y)] = np.nan
    return y


def NSE_log(obs, sim, log_method="inf.na"):
    """Nash-Sutcliffe efficiency on the logarithms, sensitive to low values.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.
    log_method : str or float, default "inf.na"
        `"inf.na"` turns `log(0)` into NaN, `"Pushpalatha2012"` shifts
        by one hundredth of the mean, and a number is added before the log.

    Returns
    -------
    float
        The efficiency, 1 being perfect.
    """
    obs = _to_float_array(obs)
    sim = _to_float_array(sim)
    if np.nansum(obs != 0) > 0 and np.nansum(sim != 0) > 0:
        return NSE(_hsa_log(obs, method=log_method),
                           _hsa_log(sim, method=log_method))
    return 0.0


def NSE_inverse(obs, sim):
    """Nash-Sutcliffe efficiency on the inverses, very sensitive to low flows.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.

    Returns
    -------
    float
        The efficiency computed on `1 / X`, 1 being perfect.
    """
    obs = _to_float_array(obs)
    sim = _to_float_array(sim)
    if np.nansum(obs != 0) > 0 and np.nansum(sim != 0) > 0:
        with np.errstate(divide="ignore"):
            return NSE(1 / obs, 1 / sim)
    return np.nan


def NSE_sqrt(obs, sim):
    """Nash-Sutcliffe efficiency on the square roots.

    A compromise between the high and the low values.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.

    Returns
    -------
    float
        The efficiency computed on the square roots, 1 being perfect.
    """
    return NSE(np.sqrt(_to_float_array(obs)),
                       np.sqrt(_to_float_array(sim)))


def _kge_short(R, AG, BETA):
    return 1 - np.sqrt((R - 1) ** 2 + (AG - 1) ** 2 + (BETA - 1) ** 2)


def KGE(obs, sim, method=1):
    """Kling-Gupta efficiency: correlation, variability ratio and bias.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.
    method : {1, 2}, default 1
        1 uses `alpha = sd(sim) / sd(obs)` (Gupta et al., 2009), 2 uses
        `gamma = CV(sim) / CV(obs)` (Kling et al., 2012).

    Returns
    -------
    float
        The efficiency, 1 being perfect.

    References
    ----------
    H. V. Gupta, H. Kling, K. K. Yilmaz, G. F. Martinez. Decomposition of
    the mean squared error and NSE performance criteria: Implications for
    improving hydrological modelling. Journal of Hydrology, 2009, 377
    (1-2), pp.80-91. https://doi.org/10.1016/j.jhydrol.2009.08.003

    H. Kling, M. Fuchs, M. Paulin. Runoff conditions in the upper Danube
    basin under an ensemble of climate change scenarios. Journal of
    Hydrology, 2012, 424, pp.264-277.
    https://doi.org/10.1016/j.jhydrol.2012.01.011
    """
    obs, sim = _clean_pair(obs, sim)
    mobs, msim = np.mean(obs), np.mean(sim)
    sobs, ssim = np.std(obs, ddof=1), np.std(sim, ddof=1)
    rso = np.corrcoef(sim, obs)[0, 1]
    beta = msim / mobs
    if method == 2:
        gamma = (ssim / msim) / (sobs / mobs)
        return _kge_short(rso, gamma, beta)
    return _kge_short(rso, ssim / sobs, beta)


def KGE_sqrt(obs, sim):
    """Kling-Gupta efficiency of Gupta et al. (2009) on the square roots.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.

    Returns
    -------
    float
        The efficiency computed on the square roots, 1 being perfect.
    """
    return KGE(np.sqrt(_to_float_array(obs)),
                       np.sqrt(_to_float_array(sim)))


def std_ratio(obs, sim):
    """Ratio of the standard deviations of a simulation and its observations.

    Parameters
    ----------
    obs : array-like
        Observed series.
    sim : array-like
        Simulated series, over the same time steps.

    Returns
    -------
    float
        `sd(sim) / sd(obs)`, 1 meaning the simulation spreads like the
        observations.
    """
    obs = _to_float_array(obs)
    sim = _to_float_array(sim)
    sd_obs = np.std(obs[~np.isnan(obs)], ddof=1)
    sd_sim = np.std(sim[~np.isnan(sim)], ddof=1)
    return sd_sim / sd_obs


def RAT(Bias, X, thresh=0.05):
    """Flag a lack of robustness of a model (Nicolle et al., 2020).

    Parameters
    ----------
    Bias : array-like
        A performance criterion, one value per sub-period or per series.
    X : array-like
        The explanatory variable it is confronted to.
    thresh : float, default 0.05
        Significance level of the correlation test.

    Returns
    -------
    bool
        True when the Spearman correlation between the criterion and the
        variable is significant at `thresh`: the criterion then depends on
        the variable, so the model does not behave the same everywhere.
    """
    b = _to_float_array(Bias)
    x = _to_float_array(X)
    ok = ~(np.isnan(b) | np.isnan(x))
    if ok.sum() <= 2:
        return np.nan
    p = stats.spearmanr(b[ok], x[ok]).pvalue
    return bool(p < thresh)
