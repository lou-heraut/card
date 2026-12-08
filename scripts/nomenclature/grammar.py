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

    python scripts/nomenclature/grammar.py QMNA-5 dtxRA_lt1mm tBFA-Wal_50p

Lit un nom, le décompose en facettes, le refuse avec sa raison ou en
tire une glose en français. Les règles sont celles de "Ce qui est
décidé" dans `dev/plans/2026-12-06_nomenclature.md`, au 2026-12-08, et
celles de "Proposé en autonomie" du même jour, qui ne sont pas encore
relues par Lou : c'est un banc d'essai, pas une norme. Les registres
sont écrits ici en dur, et iront dans un fichier de données lu par le
linter s'ils sont retenus (point 11 des propositions).

La forme d'un nom, de gauche à droite :

    préfixes-  mesure choix  cœur  -variante  _part  _conditions  -retour
    _rôle  _fenêtre ou _éclatement

La glose ne sert qu'à éprouver la grammaire : elle dit si un nom se lit
sans ambiguïté. Elle ne remplit jamais le `name` d'une fiche, qui reste
écrit à la main.
"""

import re
import sys

# ── Registres ───────────────────────────────────────────────────────────

# Grandeurs : libellé, intégrale sur un pas de temps, sens des quantiles,
# famille d'unités des seuils. L'ordre compte, les jetons longs d'abord.
#   exceed  : nombre seul, "dépassé n % du temps" (débits classés, Q90)
#   centile : nombre suivi de p, "non dépassé n % du temps" (T90p)
QUANTITY = {
    "ETP": ("évapotranspiration potentielle", "sum", "centile", "mm"),
    "SWE": ("équivalent en eau du manteau neigeux", "mean", "centile", "mm"),
    "BF": ("débit de base", "mean", "exceed", "flow"),
    "Qr": ("débit rapide", "mean", "exceed", "flow"),
    "Rl": ("précipitations liquides", "sum", "centile", "mm"),
    "Rs": ("précipitations solides", "sum", "centile", "mm"),
    "Tn": ("température minimale du jour", "mean", "centile", "C"),
    "Tx": ("température maximale du jour", "mean", "centile", "C"),
    "Tr": ("amplitude thermique du jour", "mean", "centile", "C"),
    "Tw": ("température de l'eau", "mean", "centile", "C"),
    "Q": ("débit", "mean", "exceed", "flow"),
    "R": ("précipitations", "sum", "centile", "mm"),
    "T": ("température de l'air", "mean", "centile", "C"),
    "H": ("hauteur d'eau", "mean", "exceed", "flow"),
}
PARENT = {"Rl": "R", "Rs": "R", "BF": "Q"}   # grandeurs partielles, pour f
FLOW = {"Q", "BF", "Qr"}                     # ce dont un volume s'écoule
NEEDS_VARIANT = {"BF": "Wal ou LH", "Qr": "Wal ou LH"}  # aucun défaut
STEP = {"I": "instantané", "H": "horaire", "J": "journalier",
        "M": "mensuel", "S": "saisonnier", "A": "annuel"}
STAT = {"N": "minimum", "X": "maximum"}
SEASON = {"A": "de l'année", "J": "du jour"}
MEASURE = {"start": "premier jour", "end": "dernier jour",
           "dt": "nombre de jours", "vd": "volume d'écart au seuil",
           "v": "volume écoulé", "t": "date", "f": "part",
           "c": "contribution au cumul", "i": "intensité moyenne par jour"}
EPISODE = {"LF": ("l'épisode de basses eaux", ("VCN", "QJNA", "QMNA")),
           "Flood": ("la crue du maximum annuel", ("Wal", "LH")),
           "GS": ("la saison de croissance (réservé)", None)}
# Indices : ce que la grammaire ne décompose pas. Ceux du débit de base
# exigent leur méthode, aucune n'étant privilégiée.
INDEX = {"KGE", "KGEsqrt", "NSE", "NSElog", "NSEsqrt", "NSEinv", "Bias",
         "BiasA", "STD_ratio", "CR", "CRS", "QR_ratio", "BFI", "BFM", "FDC",
         "FDC_p", "FDC_Q", "a-FDC", "epsilon_R", "epsilon_T", "RAT_R",
         "RAT_T", "RAT_ETP", "SPI", "SPEI"}
INDEX_VARIANT = {"BFI", "BFM"}
VARIANT = {"Wal": "méthode de Wallingford", "LH": "méthode de Lyne et Hollick"}
PREFIX = {"mean": "moyenne", "median": "médiane", "min": "minimum",
          "max": "maximum", "sd": "écart-type",
          "cv": "coefficient de variation", "alpha": "pente de tendance",
          "hyp": "significativité de",
          "delta": "changement entre référence et horizon de",
          "n": "nombre d'années au-delà de",
          "rp": "période de retour du seuil pour"}
MONTHS = "jan feb mar apr may jun jul aug sep oct nov dec".split()
WINDOW = {"summer": "fenêtre de l'étiage estival (1er mai au 30 novembre)",
          "winter": "fenêtre de l'étiage hivernal (1er novembre au 30 avril)",
          "JJASO": "juin à octobre", "DJF": "décembre à février",
          "MAM": "mars à mai", "JJA": "juin à août",
          "SON": "septembre à novembre",
          **{m: f"mois {m}" for m in MONTHS}}
SPLIT = {"month": "chaque mois calendaire", "season": "chaque saison",
         "yearday": "chaque jour de l'année"}
ROLE = {"obs": "observé", "sim": "simulé", "lim": "seuil"}
COMPARE = {"lt": "<", "le": "≤", "gt": ">", "ge": "≥"}
GRAIN = {"A": "chaque année", "M": "chaque mois", "S": "chaque saison",
         None: "sur la chronique"}

_Q = "|".join(QUANTITY)
_VALUE = (r"(?:\d+(?:mm|C|J)|m\d+C|0|lim|(?:" + _Q + r")\d\dp?A?)")


class Refused(ValueError):
    """Un nom que la grammaire ne lit pas, ou qu'elle interdit."""


def _cut(pattern, s):
    m = re.search(pattern + r"$", s)
    return (s[:m.start()], m) if m else (s, None)


# ── Lecture ─────────────────────────────────────────────────────────────

def parse(name):
    """Facettes d'un nom, ou `Refused` avec la raison."""
    f = {"name": name, "prefixes": [], "conditions": []}
    s = name
    while m := re.match(r"(mean|median|min|max|sd|cv|alpha|hyp|delta|n|rp)-",
                        s):
        f["prefixes"].append(m.group(1))
        s = s[m.end():]
    if "hyp" in f["prefixes"]:
        after = f["prefixes"][f["prefixes"].index("hyp") + 1:]
        if after[:1] != ["alpha"]:
            raise Refused("hyp- ne s'applique qu'à alpha-")
    if len([p for p in f["prefixes"] if p != "hyp"]) > 1:
        raise Refused("deux réductions empilées")

    s, m = _cut(r"_(month|season|yearday)", s)
    f["split"] = m and m.group(1)
    s, m = _cut(r"_(" + "|".join(WINDOW) + ")", s)
    f["window"] = m and m.group(1)
    if f["window"] and f["split"]:
        raise Refused("une fenêtre et un éclatement à la fois")
    s, m = _cut(r"_(obs|sim|lim)", s)
    f["role"] = m and m.group(1)
    s, m = _cut(r"-(\d+)", s)
    f["T"] = m and int(m.group(1))
    while True:
        s, m = _cut(r"_(lt|le|gt|ge)(" + _VALUE + ")", s)
        if not m:
            break
        f["conditions"].insert(0, (m.group(1), m.group(2)))
    if re.search(r"_(lt|le|gt|ge)\d\dp?A?$", s):
        raise Refused("seuil quantile sans sa grandeur : écrire _gtTx90p, "
                      "_ltQ90")
    if re.search(r"_(lt|le|gt|ge)", s):
        raise Refused("condition illisible")
    s, m = _cut(r"_(\d\d)p(?:(\d\d)p)?", s)
    f["share"] = m and tuple(int(g) for g in m.groups() if g)
    s, m = _cut(r"-(Wal|LH|VCN\d+|QJNA|QMNA)", s)
    f["variant"] = m and m.group(1)
    if s.endswith("_ratio") and s not in INDEX:
        raise Refused("_ratio pour une part : écrire f (fRlA)")

    if f["T"] and f["prefixes"] and f["prefixes"][0] not in ("delta", "n"):
        raise Refused("seuls delta- et n- s'appliquent à un niveau de retour")

    if s in INDEX:
        f.update(kind="index", core=s)
        if s in INDEX_VARIANT and f["variant"] not in VARIANT:
            raise Refused(f"{s} sans sa méthode : {s}-Wal ou {s}-LH")
        if f["conditions"] or f["share"]:
            raise Refused("condition ou part sur un indice")
        return f
    m = re.match(r"(start|end|dt|vd|v|t|f|c|i)(x?)(?=[A-Z])", s)
    f["measure"], f["longest"] = (m.group(1), bool(m.group(2))) if m else (
        None, False)
    body = s[m.end():] if m else s
    if body in EPISODE:
        return _check_episode(f, body)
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
        m = re.fullmatch(r"(\d\d)(p?)(A?)", rest)
        if m:
            f.update(quantity=q, quantile=(int(m.group(1)), bool(m.group(2))),
                     step=m.group(3) or None)
            return _check(f)
        m = re.fullmatch(r"(\d+J|\d+H|I|H|J|M|S|A)?(?:([NX])(A|J))?", rest)
        if m:
            f.update(quantity=q, step=m.group(1), stat=m.group(2),
                     season=m.group(3))
            return _check(f)
    raise Refused(f"cœur illisible : {body!r}")


def _check_episode(f, body):
    f.update(kind="episode", episode=body)
    meas = f["measure"]
    if not meas:
        raise Refused("un épisode se mesure : start, end, dt, t, vd")
    if meas in ("f", "c", "i") or f["longest"]:
        raise Refused(f"{meas}{'x' if f['longest'] else ''} sur un épisode")
    if f["conditions"] or f["share"]:
        raise Refused("un épisode porte déjà sa condition")
    need = EPISODE[body][1]
    if need and not (f["variant"] or "").startswith(need):  # tuple de préfixes
        raise Refused(f"{body} sans sa définition : {body}-{need[0]} …")
    if not need and f["variant"]:
        raise Refused(f"{body} n'a qu'une définition, au registre")
    return f


def _check(f):
    step, stat, q, meas = f["step"], f["stat"], f["quantity"], f["measure"]
    kind = QUANTITY[q][1]
    conds = f["conditions"]
    values = [c for c in conds if not c[1].endswith("J")]
    lengths = [c for c in conds if c[1].endswith("J")]

    if q in NEEDS_VARIANT and f["variant"] not in VARIANT:
        raise Refused(f"{q} sans sa méthode : {NEEDS_VARIANT[q]}")
    if f["variant"] and q not in NEEDS_VARIANT:
        raise Refused(f"variante sur {q}, qui n'en a pas")
    if f["quantile"]:
        n, centile = f["quantile"]
        sense = QUANTITY[q][2]
        if centile and sense == "exceed":
            raise Refused(f"quantile de {q} en sens dépassé : {q}{100 - n:02d}")
        if not centile and sense == "centile":
            raise Refused(f"quantile de {q} en centile : {q}{n:02d}p")
        if n == 0:
            raise Refused("quantile 0 : c'est un minimum ou un maximum")
        if n == 50 and f["split"]:
            raise Refused("médiane d'un régime : écrire median-…_" + f["split"])
        if meas:
            raise Refused(f"mesure sur un quantile : écrire {meas}{q}A_gt{q}{n:02d}"
                          f"{'p' if centile else ''}")
    if (step == "J" and not stat and "median" in f["prefixes"]
            and not f["split"] and not f["window"]):
        raise Refused("médiane des valeurs journalières : c'est le quantile 50")
    if f["season"] == "J" and not (step in ("I", "H") or step.endswith("H")):
        raise Refused("saison J sur un pas de temps qui n'est pas infra-journalier")
    if step == "A" and stat:
        raise Refused("statistique sur un pas de temps annuel")
    if stat and step is None:
        raise Refused("statistique sans le pas de temps de sa série")
    if step == "S" and not (f["window"] or f["split"] == "season"):
        raise Refused("pas de temps saisonnier sans saison nommée")
    single = (step == "S" and (f["window"] or f["split"])) or (
        step == "M" and (f["split"] == "month" or f["window"] in MONTHS))
    if stat and single:
        raise Refused("statistique sur un seul bloc : c'est la série elle-même")
    if step == "A" and f["window"] in MONTHS:
        raise Refused("pas de temps annuel restreint à un mois : écrire QM_jan")
    if step == "A" and f["window"] in ("DJF", "MAM", "JJA", "SON", "JJASO"):
        raise Refused("pas de temps annuel restreint à une saison : écrire "
                      "QS_DJF, dtxRS_lt1mm_DJF")
    if step == "A" and f["split"] in ("month", "season"):
        raise Refused("pas de temps annuel éclaté : écrire M ou S "
                      "(dtxRM_lt1mm_month)")
    if not f["vc"] and q == "Q" and step and step[0].isdigit() \
            and step.endswith("J"):
        raise Refused("moyenne glissante du débit en jours : VC, VCN ou VCX")

    # Les conditions portent sur les valeurs journalières, la lettre de
    # pas de temps dit le grain du résultat (règle du grain, 2026-12-08).
    for _, value in values:
        unit = QUANTITY[q][3]
        m = re.fullmatch(r"(" + _Q + r")\d\dp?A?", value)
        if m and m.group(1) != q and not (q in PARENT and
                                          m.group(1) == PARENT[q]):
            raise Refused(f"seuil {value} d'une autre grandeur que {q}")
        if value.endswith("mm") and unit != "mm":
            raise Refused(f"seuil en mm sur {q}")
        if value.endswith("C") and unit != "C":
            raise Refused(f"seuil en °C sur {q}")
    if conds and (step in ("I", "H", "J") or stat or (
            step and step[0].isdigit())):
        raise Refused("condition sur une série ou une statistique : la "
                      "condition porte sur les jours, le cœur dit le grain "
                      "(dtRA_ge20mm)")
    if len(values) > 1:
        raise Refused("deux conditions sur les valeurs : aucune règle ne les lit")
    if lengths and (not values or meas not in ("dt", "start", "end", "v", "vd")):
        raise Refused("une durée minimale d'épisode demande une condition "
                      "et une mesure d'épisode")
    if f["longest"] and meas not in ("start", "end", "dt", "v", "vd"):
        raise Refused(f"x (le plus long épisode) avec {meas}")
    if f["longest"] and not values:
        raise Refused("x sans condition")
    if f["share"]:
        if meas not in ("t", "dt") or q not in FLOW or step != "A":
            raise Refused("une part du volume écoulé se date : tBFA-Wal_50p")
        if (meas == "t") != (len(f["share"]) == 1):
            raise Refused("t prend une part, dt en prend deux")
        if len(f["share"]) == 2 and f["share"][0] >= f["share"][1]:
            raise Refused("les deux parts dans l'ordre croissant")
    if meas == "t":
        if conds:
            raise Refused("t avec une condition : écrire start ou end")
        if not (stat or f["share"]):
            raise Refused("t sans extrême ni part : la date de quoi ?")
    elif meas in ("start", "end", "dt", "vd"):
        if not values and not f["share"]:
            raise Refused(f"{meas} sans condition ni épisode")
    elif meas == "f":
        if not values and q not in PARENT:
            raise Refused("f sans condition ni grandeur partielle")
        if not values and q == "BF":
            raise Refused("part du débit de base : c'est l'indice BFI")
    elif meas == "c":
        if not values or kind != "sum":
            raise Refused("c demande une condition et une grandeur qui se cumule")
    elif meas == "i":
        if kind != "sum":
            raise Refused(f"intensité de {q}, qui s'intègre par moyenne : c'est "
                          f"{q}{step or ''}")
    elif meas == "v":
        if q not in FLOW:
            raise Refused(f"volume écoulé de {q}, qui ne s'écoule pas")
    if meas and meas != "t" and stat:
        raise Refused("mesure sur une statistique : seul t date un extrême")
    if meas and meas != "t" and step in ("I", "H", "J"):
        raise Refused("mesure sur la série journalière : le cœur dit le grain "
                      "(dtRA, fQA)")
    if conds and not meas and (stat or step is None and not f["quantile"]):
        raise Refused("condition sans mesure ni agrégat")
    return f


# ── Glose ───────────────────────────────────────────────────────────────

def _value_text(value):
    if value == "lim":
        return "le seuil fourni"
    if value.startswith("m"):
        return "−" + value[1:-1] + " °C"
    if value.endswith("C"):
        return value[:-1] + " °C"
    if value.endswith("mm"):
        return value[:-2] + " mm"
    if value.endswith("J"):
        return value[:-1] + " jours"
    if value == "0":
        return "0"
    grain = "de l'année" if value.endswith("A") else "de la chronique"
    return f"son {value.rstrip('A')} {grain}"


def gloss(f):
    """Glose française tirée des seules facettes."""
    if f["kind"] == "index":
        text = f"indice {f['core']}"
    elif f["kind"] == "episode":
        text = f"{MEASURE[f['measure']]} de {EPISODE[f['episode']][0]}"
        if f["measure"] == "t":
            text = f"date de l'extrême de {EPISODE[f['episode']][0]}"
        if f["variant"]:
            text += f", défini par {f['variant']}"
        text += ", chaque année"
    else:
        label, kind, _, _ = QUANTITY[f["quantity"]]
        step = f["step"]
        if f["quantile"]:
            n, centile = f["quantile"]
            text = (f"{label} journalière non dépassée {n} % du temps"
                    if centile else f"{label} journalier dépassé {n} % du temps")
            text += ", chaque année" if step else ", sur la chronique"
        elif step and step[0].isdigit():
            how = "moyen" if kind == "mean" else "cumulé"
            unit = ("jours glissants" if step.endswith("J")
                    else "heures glissantes")
            text = f"{label} {how} sur {step[:-1]} {unit}"
        elif step in ("I", "H", "J"):
            text = f"{label} {STEP[step]}"
        elif step:
            how = "moyen" if kind == "mean" else "cumul"
            text = f"{label}, {how} {STEP[step]}"
        else:
            text = f"{label}, sur la chronique"
        if f["stat"]:
            text = f"{STAT[f['stat']]} {SEASON[f['season']]} du {text}"
        meas = f["measure"]
        grain = GRAIN[step] if step in GRAIN else ""
        days = [f"{COMPARE[op]} {_value_text(v)}" for op, v in f["conditions"]
                if not v.endswith("J")]
        where = f" des jours où {label} {' et '.join(days)}" if days else ""
        if meas == "t" and f["share"]:
            text = (f"date où {f['share'][0]} % du volume annuel du {label} "
                    "est écoulé")
        elif meas == "dt" and f["share"]:
            text = (f"jours entre {f['share'][0]} % et {f['share'][1]} % du "
                    f"volume annuel du {label} écoulé")
        elif meas == "t":
            text = f"date du {text}"
        elif meas == "f" and not days:
            text = (f"part des {QUANTITY[PARENT[f['quantity']]][0]} sous "
                    f"forme de {label}, {grain}")
        elif meas:
            ep = " du plus long épisode" if f["longest"] else ""
            of = "" if days else f" de {label}"
            text = f"{MEASURE[meas]}{ep}{of}, {grain},{where}".rstrip(",")
        elif days:
            text = f"{text}, des seuls jours où {' et '.join(days)}"
        for op, v in f["conditions"]:
            if v.endswith("J"):
                text += f", dans des épisodes d'au moins {_value_text(v)}"
        if f.get("variant"):
            text += f" ({VARIANT[f['variant']]})"
    if f["kind"] == "index" and f.get("variant"):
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
