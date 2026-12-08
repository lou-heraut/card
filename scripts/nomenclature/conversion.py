#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Les noms d'aujourd'hui, convertis par les règles décidées.

Chaque ligne de `FIXED` et chaque règle de `_core` suit "Ce qui est
décidé" dans `dev/plans/2026-12-06_nomenclature.md`, ou la table de
renommage du même plan. La conversion lit la fiche quand le nom seul ne
suffit pas : le minimum annuel dont le maximum sert de seuil à `LF`, le
quantile que calcule un `lowLim`.

C'est la table de l'étape 3, et ce que le script d'application suivra
(`dev/plans/2026-12-08_nomenclature-application.md`, étape B3).
"""

import re

from card.method import columns_and_entries, output_columns
from inventory import corpus, input_names

# Ce qu'une règle simple ne déduit pas.
FIXED = {
    # séries de base et places : le pas de temps s'écrit, rôles _obs/_sim
    "Q": "QJ", "R": "RJ", "Rl": "RlJ", "Rs": "RsJ", "T": "TJ", "ETP": "ETPJ",
    "Q_obs": "QJ_obs", "Q_sim": "QJ_sim", "R_obs": "RJ_obs",
    "R_sim": "RJ_sim", "T_obs": "TJ_obs", "ET0_obs": "ETPJ_obs",
    # régimes : une réduction pour chaque position dans l'année
    "QJ": "mean-QJ_yearday", "QJD": "median-QJ_yearday",
    "QJC10": "mean-Q10J_yearday", "QJDC10": "median-Q10J_yearday",
    "QM": "mean-QM_month", "BFA": "mean-BFJ-Wal_yearday",
    # pluie : les codes de l'ETCCDI deviennent des notations
    "RC5": "R5J", "RCXA1": "RJXA", "RCXA5": "R5JXA",
    # parts (f) et intensités (i)
    "Rl_ratio": "fRl", "Rs_ratio": "fRs",
    "RAl_ratio": "fRlA", "RAs_ratio": "fRsA",
    "RA-mean": "iRA", "RSA-mean": "iRS", "ET0A": "iETPA",
    # débit de base et débit rapide : aucune méthode par défaut
    "BF-Wal": "BFJ-Wal", "BF-LH": "BFJ-LH", "BFM": "BFmag-Wal",
    "BFI-Wal": "fBF-Wal", "BFI-LH": "fBF-LH",
    "dQ": "QrJ-Wal", "dQXA": "QrJXA-Wal", "vBF": "vBFA-Wal",
    "startBF": "tBFA-Wal_10p", "centerBF": "tBFA-Wal_50p",
    "endBF": "tBFA-Wal_90p", "dtBF": "dtBFA-Wal_10p90p",
    "dtFlood": "dtFlood-Wal",
    # le débit journalier écrit son pas de temps devant la statistique
    "QNA": "QJNA",
    # les indices prennent leur variante en lettres
    "KGE": "KGE-Gupta", "KGEsqrt": "KGEsqrt-Gupta",
    "epsilon_R": "epsilon-R", "epsilon_T": "epsilon-T",
    "RAT_R": "RAT-R", "RAT_T": "RAT-T", "RAT_ET0": "RAT-ETP",
}
# Les mesures de l'épisode LF prennent x et la variante du seuil.
LF = {"startLF": "startx", "endLF": "endx", "dtLF": "dtx",
      "centerLF": "tx", "vLF": "vdx"}
# Noms locaux : la grammaire ne les lit pas, et c'est voulu.
LOCAL = {"lowLim", "Qlim", "QlimM", "BiasA"}
# Les fiches qui regroupent des variables disparaissent (point 12).
GROUPS = {"allLF", "allLF_summer", "allLF_winter", "median-allLF",
          "delta-allLF_H", "delta-allLF_summer_H", "delta-allLF_winter_H",
          "RA_all", "RA_ratio"}

_PREFIX = r"((?:(?:mean|median|min|max|alpha|hyp|delta|n|rp)-)*)"
_MEMBERS = ("jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|DJF|MAM|JJA|SON|"
            "JJASO|summer|winter|month|season")
_TAIL = r"((?:_(?:obs|sim))?(?:_(?:" + _MEMBERS + r"))?)$"


def _quantile(n):
    """Le débit dépassé n % du temps est le centile 100 − n."""
    return f"{100 - int(n):02d}p"


def _core(c):
    if c in FIXED:
        return FIXED[c]
    m = re.fullmatch(r"VC([NX]?)(\d+)", c)
    if m:
        return f"Q{m.group(2)}J" + (f"{m.group(1)}A" if m.group(1) else "")
    m = re.fullmatch(r"tVC([NX])(\d+)", c)
    if m:
        return f"tQ{m.group(2)}J{m.group(1)}A"
    m = re.fullmatch(r"VC([NX])(\d+)-(\d+)", c)
    if m:
        return f"Q{m.group(2)}J{m.group(1)}A-{m.group(3)}"
    m = re.fullmatch(r"Q(\d\d)(A?)", c)
    if m:
        return f"Q{_quantile(m.group(1))}{m.group(2)}"
    m = re.fullmatch(r"(ETP|Q|R|T)([MS])A(l|s)?", c)
    if m:
        return f"{m.group(1)}{m.group(3) or ''}{m.group(2)}"
    m = re.fullmatch(r"R(A)(l|s)", c)
    if m:
        return f"R{m.group(2)}A"
    m = re.fullmatch(r"dtR([MS]?)A(\d\d)mm", c)
    if m:
        return f"dtR{m.group(1) or 'A'}_ge{int(m.group(2))}mm"
    m = re.fullmatch(r"dt(CDD|CWD)([MS]?)A", c)
    if m:
        op = "lt" if m.group(1) == "CDD" else "ge"
        return f"dtxR{m.group(2) or 'A'}_{op}1mm"
    m = re.fullmatch(r"fQ(\d\d)A", c)
    if m:
        return f"fQA_gtQ{_quantile(m.group(1))}"
    return c


def convert(old, lf_variant=None):
    """Nom décidé pour un nom du corpus. `lf_variant` : le minimum annuel
    dont le maximum sert de seuil à l'épisode LF de la fiche."""
    if old in LOCAL or old in FIXED:
        return FIXED.get(old, old)
    pre, rest = re.match(_PREFIX + r"(.*)$", old).groups()
    tail = re.search(_TAIL, rest).group(1)
    core = rest[:len(rest) - len(tail)]
    if core in LF:
        return f"{pre}{LF[core]}LF-{lf_variant or 'Q10JNA'}{tail}"
    return pre + _core(core) + tail


def lf_variant(card):
    """Le minimum annuel dont le maximum sert de seuil à LF, ou None."""
    for p in card["processes"]:
        for col, e in columns_and_entries(p):
            if col == "upLim":
                base = convert(e["pos_args"][0][1])
                return re.sub(r"_(summer|winter)$", "", base)
    return None


def convert_in_card(col, entry, card):
    """Les seuils locaux qui sont des variables prennent leur nom."""
    variant = lf_variant(card)
    if col == "upLim":
        return "max-" + convert(entry["pos_args"][0][1])
    if col == "lowLim" and entry["fn_name"] == "exceedance_quantile":
        return "Q" + _quantile(round(entry["kwargs"]["p"] * 100))
    return convert(col, variant)


def card_id(card):
    """Identifiant décidé d'une fiche, ou None si elle disparaît."""
    old = card["id"]
    if old in GROUPS:
        return None
    horizon = old.endswith("_H")
    base = old[:-2] if horizon else old
    if base in ("FDC",):
        return old
    new = convert(base, lf_variant(card))
    return new + ("_H" if horizon else "")


def corpus_rows(cards=None):
    """{(ancien, décidé): {fiches}} pour les entrées et chaque colonne,
    et les fiches dont une sortie ou un intermédiaire change."""
    rows = {}
    changed_out, changed_inner = set(), set()
    for c in cards if cards is not None else corpus():
        outs = set(output_columns(c))
        for v in input_names(c):
            rows.setdefault((v, convert(v)), set()).add(c["id"])
        for p in c["processes"]:
            for col, e in columns_and_entries(p):
                new = convert_in_card(col, e, c)
                rows.setdefault((col, new), set()).add(c["id"])
                if new != col:
                    (changed_out if col in outs else changed_inner).add(c["id"])
    return rows, changed_out, changed_inner
