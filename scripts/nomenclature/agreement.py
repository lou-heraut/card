#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Le nom d'une colonne s'accorde-t-il à son calcul ?

    python scripts/nomenclature/agreement.py

Pour chaque colonne du corpus, le nom décidé (`conversion.py`) est lu
par la grammaire, et ce qu'il dit est confronté à l'étape qui calcule la
colonne : la fonction, ses arguments, le pas de temps. C'est la règle 3
de "Ce qu'une machine vérifie" (`dev/plans/2026-12-06_nomenclature.md`),
étendue au calcul, et ce que le linter reprendra
(`dev/plans/2026-12-08_nomenclature-application.md`, étape B6).

Seules les fonctions dont le sens est sûr sont confrontées : seuils,
quantiles, extrêmes et leurs dates, agrégats et leur intégration,
moyennes glissantes, parts du volume, préfixes. Une fonction absente de
`_CHECKS` n'est pas vérifiée, ce qui se lit dans `unchecked`.
"""

import collections

from card.method import columns_and_entries
from conversion import LOCAL, convert, convert_in_card
from grammar import Refused, default
from inventory import corpus, input_names

GRAIN = {"year": "A", "year-month": "M", "year-season": "S", "none": None}
WHERE = {"<": "lt", "<=": "le", ">": "gt", ">=": "ge"}
WHAT = {"length": "dt", "first": "start", "last": "end", "nanargmin": "t"}
PREFIX = {"delta": "delta", "mannkendall_slope": "alpha",
          "mannkendall_test": "hyp", "return_period": "rp",
          "circular_median": "median", "nanmedian": "median"}


def _series(f):
    """La série d'un cœur, sans sa statistique : Q10J pour Q10JNA."""
    s = f["quantity"]
    if f["moving"]:
        s += f"{f['moving'][0]}{f['moving'][1]}"
    elif f["step"] and f["stat"]:
        s += f["step"]
    return s + (f"-{f['variant']}" if f["variant"] else "")


def _arg_name(entry, i, names):
    args = [a for _, a in entry["pos_args"]]
    return names.get(args[i], args[i]) if len(args) > i else None


def check_column(new, entry, process, names):
    """Les désaccords entre le nom `new` et l'étape qui le calcule."""
    g = default()
    try:
        f = g.parse(new)
    except Refused as e:
        return [f"{new} illisible : {e}"]
    fn = entry["fn_name"]
    kw = entry["kwargs"]
    ts = process["time_step"]
    out = []

    def expect(cond, msg):
        if not cond:
            out.append(f"{new} ({fn}) : {msg}")

    grain = GRAIN.get(ts)
    if ts == "year" and f.get("window") in g._calendar_seasons:
        grain = "S"     # une valeur par an sur une saison (QS_JJASO)

    if "n" in f.get("prefixes", []):
        expect(fn == "apply_threshold" and kw.get("what") == "length"
               and kw.get("select") == "all" and ts == "none",
               "n- compte les années au-delà du seuil")
        base = new[len("n-"):]
        expect(names.get(kw.get("lim"), kw.get("lim")) == base,
               f"le seuil de n- et lim: {kw.get('lim')}")
        expect(WHERE.get(kw.get("where")) == ("ge" if f["stat"] == "X"
                                              else "le"),
               "au-delà, dans le sens de l'extrême")
        return out
    if fn in PREFIX:
        expect(PREFIX[fn] in f.get("prefixes", []),
               f"le préfixe {PREFIX[fn]}- manque")
        return out
    if f.get("kind") in ("index", "parameter"):
        return out

    if fn == "apply_threshold":
        what, select = kw.get("what"), kw.get("select")
        if f["kind"] == "object":
            expect(select not in ("longest", "all"),
                   "un objet porte sa sélection")
        else:
            expect(f["longest"] == (select == "longest"),
                   f"x et select: {select}")
        if what in WHAT:
            expect(f["measure"] == WHAT[what],
                   f"la mesure {f['measure']} et what: {what}")
        if f["kind"] == "abbreviation":
            expect(kw.get("where") == "<=", "LF compare par ≤")
        elif f["kind"] == "core":
            cond = f["condition"] or {}
            expect(cond.get("op") == WHERE.get(kw.get("where")),
                   f"l'opérateur et where: {kw.get('where')}")
            lim = kw.get("lim")
            if isinstance(lim, (int, float)):
                value = cond.get("value", "")
                number = value.lstrip("m").rstrip("mCJ")
                expect(number.isdigit() and float(number) == abs(lim)
                       and value.startswith("m") == (lim < 0),
                       f"le seuil {value} et lim: {lim}")
            elif isinstance(lim, str):
                expect(cond.get("value") == names.get(lim, lim).strip("()")
                       or cond.get("value") == names.get(lim, lim),
                       f"le seuil et lim: {lim}")
            expect(f["step"] == grain, f"le grain et time_step: {ts}")
    elif fn == "exceedance_quantile":
        expect(f["quantile"] == 100 - round(kw["p"] * 100),
               f"le centile et p: {kw['p']}")
        expect(f["step"] == grain, f"le grain et time_step: {ts}")
    elif fn == "exceedance_frequency":
        cond = f["condition"] or {}
        expect(f["measure"] == "f" and cond.get("op") == "gt",
               "une part des jours au-dessus du seuil")
        lim = kw.get("threshold")
        expect(cond.get("value") == names.get(lim, lim),
               f"le seuil et threshold: {lim}")
    elif fn in ("nanargmax", "nanargmin"):
        stat = "X" if fn == "nanargmax" else "N"
        expect(f["measure"] == "t" and f["stat"] == stat,
               f"t et la statistique {stat}")
        expect(_series(f) == _arg_name(entry, 0, names),
               f"la série {_series(f)} et l'argument "
               f"{_arg_name(entry, 0, names)}")
    elif fn in ("nanmin", "nanmax") and ts == "year":
        stat = "X" if fn == "nanmax" else "N"
        expect(not f["measure"] and f["stat"] == stat and f["period"] == "A",
               f"la statistique {stat} de l'année")
        expect(_series(f) == _arg_name(entry, 0, names),
               f"la série {_series(f)} et l'argument "
               f"{_arg_name(entry, 0, names)}")
    elif fn in ("nanmin", "nanmax", "nanmean") and ts == "none":
        p = {"nanmin": "min", "nanmax": "max", "nanmean": "mean"}[fn]
        expect(p in f.get("prefixes", []), f"le préfixe {p}- manque")
    elif fn in ("nanmean", "nansum_strict") and ts in GRAIN:
        q = g.r["quantities"][f["quantity"]]
        expect(f["step"] == grain, f"le grain et time_step: {ts}")
        if fn == "nansum_strict":
            expect(q["integration"] == "sum" and not f["measure"],
                   "un cumul, d'une grandeur qui se cumule")
        else:
            expect((q["integration"] == "mean" and not f["measure"])
                   or (q["integration"] == "sum" and f["measure"] == "i"),
                   "une moyenne : la grandeur s'intègre par moyenne, ou i")
    elif fn in ("rollmean_center", "rollsum_center"):
        q = g.r["quantities"][f["quantity"]]
        expect(f["moving"] == (kw.get("k"), "J"),
               f"la fenêtre et k: {kw.get('k')}")
        integ = "mean" if fn == "rollmean_center" else "sum"
        expect(q["integration"] == integ, f"une grandeur intégrée par {integ}")
    elif fn in ("snowmelt_timing", "snowmelt_duration"):
        if fn == "snowmelt_timing":
            share = (round(kw["fraction"] * 100),)
            expect(f["measure"] == "t", "t")
        else:
            share = (round(kw["fraction1"] * 100), round(kw["fraction2"] * 100))
            expect(f["measure"] == "dt", "dt")
        expect(f["share"] == share, f"la part et {share}")
        expect(f["quantity"] == "BF" and f["variant"] == kw.get("method"),
               f"le débit de base de la méthode {kw.get('method')}")
    elif fn == "snowmelt_volume":
        expect(f["measure"] == "v" and f["quantity"] == "BF"
               and f["variant"] == kw.get("method"),
               f"le volume du débit de base {kw.get('method')}")
    elif fn == "baseflow":
        expect(f["quantity"] == "BF" and f["variant"] == kw.get("method")
               and f["step"] == "J", f"BFJ-{kw.get('method')}")
    elif fn == "return_level":
        expect(f["T"] is not None, "un niveau de retour")
    return out


_CHECKED = {"apply_threshold", "exceedance_quantile", "exceedance_frequency",
            "nanargmax", "nanargmin", "nanmin", "nanmax", "nanmean",
            "nansum_strict", "rollmean_center", "rollsum_center",
            "snowmelt_timing", "snowmelt_duration", "snowmelt_volume",
            "baseflow", "return_level", *PREFIX}


def check_card(card):
    """Les désaccords d'une fiche entière."""
    names = {v: convert(v) for v in input_names(card)}
    out = []
    for p in card["processes"]:
        for col, e in columns_and_entries(p):
            names[col] = convert_in_card(col, e, card)
    for p in card["processes"]:
        for col, e in columns_and_entries(p):
            if col in LOCAL or names[col] in LOCAL:
                continue
            out += check_column(names[col], e, p, names)
    return out


def unchecked(cards=None):
    """Les fonctions du corpus que ce contrôle ne confronte pas."""
    count = collections.Counter()
    for c in cards if cards is not None else corpus():
        for p in c["processes"]:
            for _, e in columns_and_entries(p):
                if e["fn_name"] not in _CHECKED:
                    count[e["fn_name"]] += 1
    return count


if __name__ == "__main__":
    cards = corpus()
    problems = [m for c in cards for m in check_card(c)]
    print("\n".join(problems) or "aucun désaccord")
    print("non confrontées :", dict(unchecked(cards)))
