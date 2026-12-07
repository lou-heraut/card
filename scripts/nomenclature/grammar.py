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

    python scripts/nomenclature/grammar.py QMNA-5 mean-QJ_yearday Q90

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

# Grandeurs : libellé, article, intégrale sur un pas de temps, et sens
# de leurs quantiles. L'ordre compte : les jetons longs d'abord.
#   exceed : nombre seul, "dépassé n % du temps" (débits classés, Q90)
#   centile : nombre suivi de p, "non dépassé n % du temps" (T90p)
QUANTITY = {
    "ETP": ("évapotranspiration potentielle", "de l'", "sum", "centile"),
    "SWE": ("équivalent en eau du manteau neigeux", "de l'", "mean",
            "centile"),
    "BF": ("débit de base", "du ", "mean", "exceed"),
    "Qr": ("débit rapide", "du ", "mean", "exceed"),
    "Rl": ("précipitations liquides", "des ", "sum", "centile"),
    "Rs": ("précipitations solides", "des ", "sum", "centile"),
    "Tn": ("température minimale de l'air", "de la ", "mean", "centile"),
    "Tx": ("température maximale de l'air", "de la ", "mean", "centile"),
    "Tw": ("température de l'eau", "de la ", "mean", "centile"),
    "Q": ("débit", "du ", "mean", "exceed"),
    "R": ("précipitations", "des ", "sum", "centile"),
    "T": ("température de l'air", "de la ", "mean", "centile"),
    "H": ("hauteur d'eau", "de la ", "mean", "exceed"),
}
DAILY = {"Tn", "Tx"}              # grandeurs journalières par définition
PARENT = {"Rl": "R", "Rs": "R", "BF": "Q"}   # grandeurs partielles, pour _ratio
STEP = {"I": "instantané", "H": "horaire", "J": "journalier",
        "M": "mensuel", "S": "saisonnier", "A": "annuel"}
STAT = {"N": "minimum", "X": "maximum"}
SEASON = {"A": "de l'année", "J": "du jour"}
WELD = {"start": "début", "center": "centre", "end": "fin",
        "dt": "nombre de jours", "t": "date", "v": "volume",
        "f": "fréquence des jours"}
EPISODE = {"LF": "l'épisode de basses eaux",
           "Flood": "la crue annuelle",
           "CDD": "la plus longue suite de jours secs",
           "CWD": "la plus longue suite de jours humides",
           "BF": "la saison des écoulements lents"}
# BFI : exception écrite, son I est celui d'"index", pas l'instantané.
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
ROLE = {"obs": "observé", "sim": "simulé", "lim": "seuil"}
COMPARE = {"lt": "<", "le": "≤", "gt": ">", "ge": "≥"}
QUANTILE = r"(\d\d)(p?)"


class Refused(ValueError):
    """Un nom que la grammaire ne lit pas, ou qu'elle interdit."""


def _cut(pattern, s):
    m = re.search(pattern + r"$", s)
    return (s[:m.start()], m) if m else (s, None)


def parse(name):
    """Facettes d'un nom, ou `Refused` avec la raison."""
    f = {"name": name, "prefixes": []}
    s = name
    while m := re.match(r"(mean|median|min|max|sd|cv|alpha|hyp|delta|n|rp)-",
                        s):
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
    s, m = _cut(r"_(obs|sim|lim)", s)
    f["role"] = m and m.group(1)
    s, m = _cut(r"_(lt|le|gt|ge)(\d+(?:mm|C)|lim|Q\d\d|\d\dp)", s)
    f["condition"] = m and (m.group(1), m.group(2))
    s, m = _cut(r"_ratio", s)
    f["ratio"] = bool(m)
    if f["ratio"] and s + "_ratio" in INDEX:   # STD_ratio, QR_ratio
        s, f["ratio"] = s + "_ratio", False
    s, m = _cut(r"-(\d+)", s)
    f["T"] = m and int(m.group(1))
    s, m = _cut(r"-(" + "|".join(VARIANT) + ")", s)
    f["variant"] = m and m.group(1)
    if f["window"] and f["split"]:
        raise Refused("une fenêtre et un éclatement à la fois")
    if f["T"] and f["prefixes"] and f["prefixes"][0] not in ("delta", "n"):
        raise Refused("seuls delta- et n- s'appliquent à un niveau de retour")
    if f["condition"] and f["condition"][0] in ("gt", "ge") and re.fullmatch(
            r"Q\d\d|\d\dp", f["condition"][1]):
        raise Refused("au-dessus d'un quantile : écrire fQ01A ou dtQ10A")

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
    f.update(kind="core", quantity=None, step=None, stat=None, season=None,
             quantile=None, vc=False)
    m = re.fullmatch(r"VC([NX]?)(\d+)", body)
    if m:
        if int(m.group(2)) < 2:
            raise Refused("VC sur un jour : c'est QJ, QJNA ou QJXA")
        f.update(quantity="Q", step=f"{m.group(2)}J", vc=True,
                 stat=m.group(1) or None, season="A" if m.group(1) else None)
        return _check(f)
    for q in QUANTITY:
        if not body.startswith(q):
            continue
        rest = body[len(q):]
        if f["ratio"] and rest == "":   # part sur la chronique, comme Q90
            f.update(quantity=q)
            return _check(f)
        m = re.fullmatch(QUANTILE + r"(A?)", rest)
        if m:
            f.update(quantity=q, step="J", quantile=(int(m.group(1)),
                     bool(m.group(2))), season=m.group(3) or None)
            return _check(f)
        m = re.fullmatch(r"(\d+J|\d+H|I|H|J|M|S|A)(?:([NX])(A|J))?(A)?", rest)
        if m:
            f.update(quantity=q, step=m.group(1), stat=m.group(2),
                     season=m.group(3) or m.group(4))
            return _check(f)
    raise Refused(f"cœur illisible : {body!r}")


def _check(f):
    step, stat, season, q = f["step"], f["stat"], f["season"], f["quantity"]
    if f["ratio"]:
        if q == "BF":
            raise Refused("part du débit de base : c'est l'indice BFI")
        if q not in PARENT:
            raise Refused(f"_ratio sur {q}, qui n'est la part d'aucune grandeur")
        if f["weld"] or f["quantile"] or stat:
            raise Refused("_ratio sur un soudé, un quantile ou une statistique")
        if step is None:
            return f
    if f["quantile"]:
        n, centile = f["quantile"]
        sense = QUANTITY[q][3]
        if centile and sense == "exceed":
            raise Refused(f"quantile de {q} en sens dépassé : Q{100 - n:02d}")
        if not centile and sense == "centile":
            raise Refused(f"quantile de {q} en centile : {q}{n:02d}p")
        if n == 0:
            raise Refused("quantile 0 : c'est un minimum ou un maximum")
        if n == 50 and f["split"]:
            raise Refused("médiane d'un régime : écrire median-…_" + f["split"])
    if (q in QUANTITY and "median" in f["prefixes"] and step == "J"
            and not f["quantile"] and not f["split"] and not f["window"]
            and not stat):
        raise Refused("médiane des valeurs journalières : c'est le quantile 50")
    if season and not stat and not f["weld"] and not f["quantile"]:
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
    if not f["vc"] and q == "Q" and step[0].isdigit() and step.endswith("J"):
        raise Refused("moyenne glissante du débit en jours : VC, VCN ou VCX")
    weld, cond = f["weld"], f["condition"]
    if weld == "f" and not (cond or f["quantile"]) and q in PARENT:
        raise Refused(f"synonyme de la part : écrire {q}{step or ''}_ratio")
    if weld == "f" and not (cond or f["quantile"]):
        raise Refused("f sans condition ni quantile")
    if weld == "dt" and not (cond or f["quantile"]):
        raise Refused("dt sur une série sans condition ni quantile")
    if weld in ("f", "dt") and f["quantile"] and f["season"] != "A":
        raise Refused("fréquence d'un quantile : par an, donc …A")
    if cond and not weld:
        raise Refused("condition sans soudé")
    return f


def _quantile_text(f, label):
    n, centile = f["quantile"]
    if centile:
        return f"{label} journalière non dépassée {n} % du temps (centile {n})"
    return f"{label} journalier dépassé {n} % du temps"


def gloss(f):
    """Glose française tirée des seules facettes."""
    if f["kind"] == "index":
        text = f"indice {f['core']}"
    elif f["kind"] == "episode":
        text = f"{WELD[f['weld']]} de {EPISODE[f['episode']]}, chaque année"
    else:
        label, article, kind, _ = QUANTITY[f["quantity"]]
        step = f["step"]
        if f["quantile"]:
            series = _quantile_text(f, label)
        elif step is None:
            series = label
        elif step[0].isdigit():
            how = "moyen" if kind == "mean" else "cumulé"
            unit = "jours" if step.endswith("J") else "heures"
            series = f"{label} {how} sur {step[:-1]} {unit} glissants"
        elif step == "J" and f["quantity"] in DAILY:
            series = label + " du jour"
        else:
            series = f"{label} {STEP[step]}"
        if f["stat"]:
            text = f"{STAT[f['stat']]} {SEASON[f['season']]} {article}{series}"
        elif f["quantile"] and not f["weld"]:
            where = "chaque année" if f["season"] else (
                "sur la chronique" if not f["split"] else "")
            text = f"{series}, {where}".rstrip(", ")
        else:
            text = series
        if f["ratio"]:
            where = "sur la chronique" if step is None else f"pas {STEP[step]}"
            text = (f"part des {QUANTITY[PARENT[f['quantity']]][0]} "
                    f"sous forme de {label}, {where}")
        elif f["weld"] in ("f", "dt") and f["quantile"]:
            text = (f"{WELD[f['weld']]} au-dessus du "
                    f"{_quantile_text(f, label)} sur la chronique, chaque année")
        elif f["weld"] in ("f", "dt"):
            text = f"{WELD[f['weld']]} où le {series}"
        elif f["weld"]:
            text = f"{WELD[f['weld']]} : {text}"
        if f["condition"]:
            op, value = f["condition"]
            if value == "lim":
                value = "le seuil fourni"
            elif value.startswith("Q") or value.endswith("p"):
                value = f"son {value} sur la chronique"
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
        text = f"{PREFIX[p]} ({text})"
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
