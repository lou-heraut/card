#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Prototype de la grammaire proposée pour nommer une variable.

    python scripts/nomenclature/grammar.py QMNA-5 mean-QJ_yearday Q10A

Lit un nom, le décompose en facettes, le refuse avec sa raison ou en
tire une glose en français. Les règles sont celles de la section "La
proposition" de `dev/plans/2026-12-06_nomenclature.md`, telles que
proposées le 2026-12-06 et pas encore validées : c'est un banc d'essai,
pas une norme. Les registres sont écrits ici en dur ; s'ils sont
retenus, ils iront dans un fichier de données lu par le linter.

La glose ne sert qu'à éprouver la grammaire : elle dit si un nom se lit
sans ambiguïté. Elle ne remplit jamais le `name` d'une fiche, qui reste
écrit à la main.
"""

import re
import sys

# Grandeurs : libellé, article, intégrale sur un pas de temps. L'ordre
# compte : on essaie les jetons les plus longs d'abord.
QUANTITY = {
    "ETP": ("évapotranspiration potentielle", "de l'", "sum"),
    "SWE": ("équivalent en eau du manteau neigeux", "de l'", "mean"),
    "BF": ("débit de base", "du ", "mean"),
    "Qr": ("débit rapide", "du ", "mean"),
    "Rl": ("précipitations liquides", "des ", "sum"),
    "Rs": ("précipitations solides", "des ", "sum"),
    "Tn": ("température minimale journalière de l'air", "de la ", "mean"),
    "Tx": ("température maximale journalière de l'air", "de la ", "mean"),
    "Tw": ("température de l'eau", "de la ", "mean"),
    "Q": ("débit", "du ", "mean"),
    "R": ("précipitations", "des ", "sum"),
    "T": ("température de l'air", "de la ", "mean"),
    "H": ("hauteur d'eau", "de la ", "mean"),
}
DAILY = {"Tn", "Tx"}              # grandeurs journalières par définition
PARENT = {"Rl": "R", "Rs": "R"}   # pour le soudé f d'une grandeur partielle
STEP = {"I": "instantané", "H": "horaire", "J": "journalier",
        "M": "mensuel", "S": "saisonnier", "A": "annuel"}
STAT = {"N": "minimum", "X": "maximum", "D": "médiane"}
SEASON = {"A": "de l'année", "J": "du jour"}
WELD = {"start": "début", "center": "centre", "end": "fin",
        "dt": "durée", "t": "date", "v": "volume", "f": "fraction"}
EPISODE = {"LF": "l'épisode de basses eaux",
           "Flood": "la crue annuelle",
           "CDD": "la plus longue suite de jours secs",
           "CWD": "la plus longue suite de jours humides",
           "BF": "la saison des écoulements lents"}
INDEX = {"KGE", "KGEsqrt", "NSE", "NSElog", "NSEsqrt", "NSEinv", "Bias",
         "BiasA", "STD_ratio", "CR", "CRS", "QR_ratio", "BFI", "BFM", "FDC",
         "FDC_p", "FDC_Q", "a-FDC", "epsilon_R", "epsilon_T", "RAT_R",
         "RAT_T", "RAT_ETP"}
VARIANT = {"LH": "méthode de Lyne et Hollick"}   # Wallingford par défaut
PREFIX = {"mean": "moyenne", "median": "médiane", "min": "minimum",
          "max": "maximum", "sd": "écart-type",
          "cv": "coefficient de variation", "alpha": "pente de tendance",
          "hyp": "significativité de",
          "delta": "changement entre référence et horizon de",
          "n": "nombre d'années au-delà de",
          "rp": "période de retour du seuil pour"}
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
WINDOW = {"summer": "fenêtre du 1er mai au 30 novembre",
          "winter": "fenêtre du 1er novembre au 30 avril",
          "JJASO": "juin à octobre", "DJF": "décembre à février",
          "MAM": "mars à mai", "JJA": "juin à août",
          "SON": "septembre à novembre",
          **{m: f"mois {m}" for m in MONTHS}}
SPLIT = {"month": "chaque mois calendaire", "season": "chaque saison",
         "yearday": "chaque jour de l'année"}
ROLE = {"obs": "observé", "sim": "simulé", "ref": "de référence",
        "lim": "seuil"}
COMPARE = {"lt": "<", "le": "≤", "gt": ">", "ge": "≥"}


class Refused(ValueError):
    """Un nom que la grammaire ne lit pas, ou qu'elle interdit."""


def _cut(pattern, s):
    m = re.search(pattern + r"$", s)
    return (s[:m.start()], m) if m else (s, None)


def parse(name):
    """Facettes d'un nom, ou `Refused` avec la raison."""
    f = {"name": name, "prefixes": []}
    s = name
    while m := re.match(r"(mean|median|min|max|sd|cv|alpha|hyp|delta|n|rp"
                        r"|p(\d\d))-", s):
        if m.group(2) and int(m.group(2)) in (0, 50):
            raise Refused("p00- et p50- s'écrivent min- et median-")
        f["prefixes"].append(m.group(1))
        s = s[m.end():]
    reductions = [p for p in f["prefixes"] if p != "hyp"]
    if "hyp" in f["prefixes"]:
        after = f["prefixes"][f["prefixes"].index("hyp") + 1:]
        if after[:1] != ["alpha"]:
            raise Refused("hyp- ne s'applique qu'à alpha-")
    if len(reductions) > 1:
        raise Refused("deux réductions empilées")

    s, m = _cut(r"_(month|season|yearday)", s)
    f["split"] = m and m.group(1)
    s, m = _cut(r"_(" + "|".join(WINDOW) + ")", s)
    f["window"] = m and m.group(1)
    s, m = _cut(r"_(obs|sim|ref|lim)", s)
    f["role"] = m and m.group(1)
    s, m = _cut(r"_(lt|le|gt|ge)(\d+(?:mm|C)|lim|P\d\d)", s)
    f["condition"] = m and (m.group(1), m.group(2))
    s, m = _cut(r"-(\d+)", s)
    f["T"] = m and int(m.group(1))
    s, m = _cut(r"-(" + "|".join(VARIANT) + ")", s)
    f["variant"] = m and m.group(1)
    if f["window"] and f["split"]:
        raise Refused("une fenêtre et un éclatement à la fois")
    if f["T"] and f["prefixes"] and f["prefixes"][0] not in ("delta", "n"):
        raise Refused("seuls delta- et n- s'appliquent à un niveau de retour")

    if s in INDEX:
        f["kind"] = "index"
        f["core"] = s
        return f
    m = re.match(r"(start|center|end|dt|t|v|f)?(.*)$", s)
    f["weld"], body = m.group(1), m.group(2)
    if f["weld"] and body in EPISODE:
        if f["weld"] == "t":
            raise Refused("t sur un épisode : écrire start, center ou end")
        f["kind"] = "episode"
        f["episode"] = body
        return f
    m = re.fullmatch(r"VC([NX])(\d+)", body)
    if m:
        if int(m.group(2)) < 2:
            raise Refused("VC sur un jour : c'est QJNA ou QJXA")
        f.update(kind="core", quantity="Q", step=f"{m.group(2)}J",
                 stat=m.group(1), season="A", vc=True)
        return _check(f)
    for q in QUANTITY:
        if body.startswith(q):
            m = re.fullmatch(r"(\d+J|\d+H|I|H|J|M|S|A)"
                             r"(?:(N|X|D|P\d\d)(A|J))?(A)?", body[len(q):])
            if m:
                f.update(kind="core", quantity=q, step=m.group(1),
                         stat=m.group(2), season=m.group(3) or m.group(4),
                         vc=False)
                return _check(f)
    raise Refused(f"cœur illisible : {body!r}")


def _check(f):
    step, stat, season = f["step"], f["stat"], f["season"]
    moving = step[0].isdigit()
    if stat and stat.startswith("P") and int(stat[1:]) in (0, 50):
        raise Refused("P00 et P50 s'écrivent N et D")
    if season and not stat and not f["weld"]:
        raise Refused("saison sans statistique")
    if season == "J" and step not in ("I", "H") and not step.endswith("H"):
        raise Refused("saison J sur un pas de temps qui n'est pas infra-journalier")
    if step == "A" and stat:
        raise Refused("statistique sur un pas de temps annuel")
    if step == "S" and not (f["window"] or f["split"] == "season"):
        raise Refused("pas de temps saisonnier sans saison nommée")
    single = (step == "S" and (f["window"] or f["split"])) or (
        step == "M" and (f["split"] == "month" or f["window"] in MONTHS))
    if stat and single:
        raise Refused("statistique sur un seul bloc : c'est la série elle-même")
    if step == "A" and f["window"]:
        raise Refused("pas de temps annuel restreint : écrire QM_jan ou QS_JJASO")
    if (not f["vc"] and f["quantity"] == "Q" and moving
            and step.endswith("J") and stat in ("N", "X")):
        raise Refused("s'écrit VCN ou VCX")
    if f["weld"] == "f" and not f["condition"] and f["quantity"] not in PARENT:
        raise Refused("f sans condition ni grandeur partielle")
    if f["weld"] == "dt" and not f["condition"]:
        raise Refused("dt sur une série sans condition")
    if f["condition"] and not f["weld"]:
        raise Refused("condition sans soudé")
    return f


def gloss(f):
    """Glose française tirée des seules facettes."""
    if f["kind"] == "index":
        text = f"indice {f['core']}"
    elif f["kind"] == "episode":
        text = f"{WELD[f['weld']]} de {EPISODE[f['episode']]}, chaque année"
    else:
        label, article, kind = QUANTITY[f["quantity"]]
        step = f["step"]
        if step[0].isdigit():
            how = "moyen" if kind == "mean" else "cumulé"
            unit = "jours" if step.endswith("J") else "heures"
            series = f"{label} {how} sur {step[:-1]} {unit} glissants"
        elif step == "J" and f["quantity"] in DAILY:
            series = label
        else:
            series = f"{label} {STEP[step]}"
        if f["stat"]:
            st = STAT.get(f["stat"]) or (
                f"quantile non dépassé {int(f['stat'][1:])} % du temps")
            text = f"{st} {SEASON[f['season']]} {article}{series}"
        else:
            text = series
        if f["weld"] == "f" and not f["condition"]:
            text = (f"part des {QUANTITY[PARENT[f['quantity']]][0]} "
                    f"sous forme de {label}, chaque année")
        elif f["weld"] == "dt":
            text = f"nombre de jours où le {series}"
        elif f["weld"]:
            text = f"{WELD[f['weld']]} : {text}"
        if f["condition"]:
            op, value = f["condition"]
            if value == "lim":
                value = "le seuil fourni"
            elif value.startswith("P"):
                value = f"son quantile {int(value[1:])} % sur la chronique"
            text += f" {COMPARE[op]} {value}, chaque année"
    if f.get("variant"):
        text += f" ({VARIANT[f['variant']]})"
    if f.get("T"):
        text = f"niveau de retour {f['T']} ans du {text}"
    if f.get("role"):
        text += f", {ROLE[f['role']]}"
    if f.get("window"):
        text += f", {WINDOW[f['window']]}"
    for p in reversed(f["prefixes"]):
        word = PREFIX.get(p) or f"quantile non dépassé {int(p[1:])} %"
        text = f"{word} ({text})"
    if f.get("split"):
        text += f", pour {SPLIT[f['split']]}"
    return text


def read(name):
    """Glose, ou la raison du refus."""
    try:
        return True, gloss(parse(name))
    except Refused as e:
        return False, f"REFUSÉ : {e}"


if __name__ == "__main__":
    for name in sys.argv[1:]:
        print(f"{name:<26} {read(name)[1]}")
