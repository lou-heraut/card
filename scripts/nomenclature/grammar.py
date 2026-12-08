#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Analyseur de la grammaire qui nomme une variable de card.

    python scripts/nomenclature/grammar.py QMNA-5 dtxRA_lt1mm tBFA-Wal_50p

Lit un nom, le décompose en facettes, le refuse avec sa raison ou en
tire une glose en français. Les règles sont celles de "Ce qui est
décidé" dans `dev/plans/2026-12-06_nomenclature.md`, telles que Lou les
a tranchées le 2026-12-08. Le vocabulaire n'est pas ici : il est lu dans
`src/card/nomenclature.yaml`, si bien qu'un jeton nouveau s'ajoute au
registre sans toucher au code. Ce fichier passera dans le paquet quand
le linter le lira (`dev/plans/2026-12-08_nomenclature-application.md`,
étape B6).

La forme d'un nom, de gauche à droite :

    préfixes-  mesure x  cœur  -variante  -retour  _part  _condition
    _durée  _rôle  _fenêtre ou _éclatement

Le cœur est une grandeur suivie de son pas de temps et de sa
statistique (`QJXA`), un quantile (`Q10p`), une abréviation (`LF`), un
objet du registre (`Flood`) ou un indice lu en entier (`KGE`).

La glose ne sert qu'à éprouver la grammaire : elle dit si un nom se lit
sans ambiguïté. Elle ne remplit jamais le `name` d'une fiche, qui reste
écrit à la main.
"""

import re
import sys
from pathlib import Path

import yaml

REGISTRY = Path(__file__).resolve().parents[2] / "src" / "card" / "nomenclature.yaml"
OPERATORS = ("lt", "le", "gt", "ge")


class Refused(ValueError):
    """Un nom que la grammaire ne lit pas, ou qu'elle interdit."""


def _alt(tokens):
    """Alternative d'expression régulière, les jetons longs d'abord."""
    return "|".join(re.escape(t) for t in sorted(tokens, key=len, reverse=True))


def _cut(pattern, s):
    """Coupe `pattern` à la fin de `s` : (reste, correspondance ou None)."""
    m = re.search("(?:" + pattern + r")$", s)
    return (s[:m.start()], m) if m else (s, None)


def _cut_parenthesized(s):
    """Coupe un seuil entre parenthèses à la fin de `s`, précédé de son
    opérateur : (reste, opérateur, contenu) ou None."""
    if not s.endswith(")"):
        return None
    depth = 0
    for i in range(len(s) - 1, -1, -1):
        depth += {")": 1, "(": -1}.get(s[i], 0)
        if depth == 0:
            break
    else:
        raise Refused("parenthèses déséquilibrées")
    m = re.search(r"_(" + "|".join(OPERATORS) + r")$", s[:i])
    if not m:
        raise Refused("des parenthèses ne servent qu'au seuil d'une condition")
    return s[:m.start()], m.group(1), s[i + 1:-1]


class Grammar:
    """La grammaire, sur un registre donné (celui du dépôt par défaut)."""

    def __init__(self, registry=None):
        if registry is None:
            registry = yaml.safe_load(REGISTRY.read_text(encoding="utf-8"))
        self.r = registry
        r = registry
        self._prefix = re.compile(r"(" + _alt(r["prefixes"]) + r")-")
        self._split = "_(" + _alt(r["splits"]) + ")"
        self._window = "_(" + _alt(r["windows"]) + ")"
        self._role = "_(" + _alt(r["roles"]) + ")"
        self._measure = re.compile(
            r"(" + _alt(r["measures"]) + r")(" + re.escape(r["longest"]["token"])
            + r"?)(?=[A-Z])")
        units = _alt(r["threshold_units"])
        neg = re.escape(r["threshold_negative"])
        self._value = (r"\d+(?:" + units + r")|" + neg + r"\d+(?:" + units
                       + r")|0|" + re.escape(r["threshold_supplied"])
                       + r"|[A-Z][A-Za-z0-9]*")
        self._duration = (r"_(" + "|".join(OPERATORS) + r")(\d+)"
                          + re.escape(r["duration"]["unit"]))
        self._quantities = sorted(r["quantities"], key=len, reverse=True)
        steps = "".join(r["steps"])
        moving = "".join(k for k, v in r["steps"].items() if v.get("moving"))
        stats = "".join(r["statistics"])
        periods = "".join(r["statistic_periods"])
        self._core_moving = re.compile(
            rf"(\d+)([{moving}])(?:([{stats}])([{periods}])|([{steps}]))?")
        self._core_plain = re.compile(
            rf"([{steps}])?(?:([{stats}])([{periods}]))?")
        self._months = set(r["splits"]["month"]["members"])
        self._calendar_seasons = {k for k, v in r["windows"].items()
                                  if "months" in v and len(v["months"]) > 1}

    # ── Lecture ─────────────────────────────────────────────────────────

    def parse(self, name):
        """Facettes d'un nom, ou `Refused` avec la raison."""
        r = self.r
        if name in r["parameters"]:
            return {"name": name, "kind": "parameter"}
        f = {"name": name, "prefixes": [], "condition": None,
             "duration": None, "share": None, "T": None, "variant": None,
             "measure": None, "longest": False}
        s = name
        while m := self._prefix.match(s):
            f["prefixes"].append(m.group(1))
            s = s[m.end():]
        self._check_prefixes(f["prefixes"])

        s, m = _cut(self._split, s)
        f["split"] = m and m.group(1)
        s, m = _cut(self._window, s)
        f["window"] = m and m.group(1)
        if f["window"] and f["split"]:
            raise Refused("une fenêtre et un éclatement à la fois")
        s, m = _cut(self._role, s)
        f["role"] = m and m.group(1)

        s = self._cut_conditions(s, f)

        s, m = _cut(r"_(\d\d)p(?:(\d\d)p)?", s)
        f["share"] = m and tuple(int(g) for g in m.groups() if g)
        s, m = _cut(r"-(\d+)", s)
        f["T"] = m and int(m.group(1))
        for p in f["prefixes"]:
            if r["prefixes"][p].get("needs_return_level") and f["T"] is None:
                raise Refused(f"{p}- compte au-delà d'un niveau de retour : "
                              f"{p}-QJXA-10")

        if s.endswith("_ratio") and s not in r["indices"]:
            raise Refused("_ratio pour une part : écrire f (fRlA)")
        if s not in r["indices"]:
            s, m = _cut(r"-([A-Za-z][A-Za-z0-9]*)", s)
            f["variant"] = m and m.group(1)
        if s in r["indices"]:
            return self._check_index(f, s)

        m = self._measure.match(s)
        if m:
            f["measure"], f["longest"] = m.group(1), bool(m.group(2))
            s = s[m.end():]
        if s in r["abbreviations"]:
            return self._check_abbreviation(f, s)
        if s in r["objects"]:
            return self._check_object(f, s)
        return self._check_core(f, self._read_core(s, f))

    def _check_prefixes(self, prefixes):
        r = self.r["prefixes"]
        for i, p in enumerate(prefixes):
            before = r[p].get("before")
            if before and prefixes[i + 1:i + 2] != [before]:
                raise Refused(f"{p}- ne s'applique qu'à {before}-")
        if len([p for p in prefixes if not r[p].get("before")]) > 1:
            raise Refused("deux réductions empilées")

    def _cut_conditions(self, s, f):
        """Coupe la durée puis la condition sur les valeurs, à la fin."""
        s, m = _cut(self._duration, s)
        if m:
            op, n = m.group(1), int(m.group(2))
            if op not in self.r["duration"]["operators"]:
                raise Refused("une durée minimale d'épisode s'écrit _ge3J")
            f["duration"] = (op, n)
        par = _cut_parenthesized(s)
        if par:
            s, op, inner = par
            facets = self._threshold(inner)
            if not self._composite(facets):
                raise Refused(f"parenthèses autour d'un seuil simple : "
                              f"écrire _{op}{inner}")
            f["condition"] = {"op": op, "value": inner, "facets": facets,
                              "parens": True}
        else:
            s, m = _cut(r"_(" + "|".join(OPERATORS) + r")(" + self._value
                        + r")", s)
            if m:
                value = m.group(2)
                facets = self._threshold(value) if value[0].isupper() else None
                f["condition"] = {"op": m.group(1), "value": value,
                                  "facets": facets, "parens": False}
        if re.search(self._duration + "$", s):
            raise Refused("la durée vient après la condition sur les valeurs "
                          "(_gt30C_ge3J)")
        if re.search(r"_(" + "|".join(OPERATORS) + r")\d\dp?A?$", s):
            raise Refused("seuil quantile sans sa grandeur : écrire _gtTx90p, "
                          "_ltQ10p")
        if re.search(r"_(" + "|".join(OPERATORS) + r")m?\d+[.,]\d", s):
            raise Refused("un seuil décimal n'a pas encore d'écriture")
        if re.search(r"_(" + "|".join(OPERATORS) + r")m?\d+$", s):
            raise Refused("seuil sans unité : un nombre s'écrit avec son unité "
                          "(20mm, 0C), un débit se compare à lim ou à une "
                          "variable")
        if re.search(r"_(" + "|".join(OPERATORS) + r")", s):
            if f["condition"]:
                raise Refused("deux conditions sur les valeurs : aucune règle "
                              "ne les lit, un seuil qui en porte une s'écrit "
                              "entre parenthèses")
            raise Refused("condition illisible : un seuil qui porte un préfixe "
                          "ou un suffixe s'écrit entre parenthèses")
        if f["duration"] and not f["condition"]:
            raise Refused("une durée minimale demande une condition sur les "
                          "valeurs")
        return s

    def _threshold(self, name):
        try:
            facets = self.parse(name)
        except Refused as e:
            raise Refused(f"seuil {name} illisible ({e})") from None
        if facets["kind"] not in ("core",) or facets["measure"]:
            raise Refused(f"seuil {name} : une valeur de la grandeur, sans "
                          "mesure")
        return facets

    @staticmethod
    def _composite(facets):
        return bool(facets["prefixes"] or facets["window"] or facets["split"]
                    or facets["role"] or facets["T"] or facets["condition"]
                    or facets["variant"] or facets["share"])

    def _read_core(self, body, f):
        """Grandeur, pas de temps, statistique ou quantile."""
        if body.startswith("VC"):
            raise Refused("VC n'est plus un jeton : la moyenne glissante du "
                          "débit s'écrit Q10J, son minimum annuel Q10JNA")
        for q in self._quantities:
            if not body.startswith(q):
                continue
            rest = body[len(q):]
            core = {"quantity": q, "step": None, "moving": None, "stat": None,
                    "period": None, "quantile": None}
            m = re.fullmatch(r"(\d\d)(p?)([AMS]?)", rest)
            if m:
                if not m.group(2):
                    raise Refused(
                        f"un quantile s'écrit avec p, au sens du "
                        f"non-dépassement : {q}{100 - int(m.group(1)):02d}p"
                        f"{m.group(3)} pour l'ancien {body}")
                core.update(quantile=int(m.group(1)), step=m.group(3) or None)
                return core
            m = self._core_moving.fullmatch(rest)
            if m:
                core.update(moving=(int(m.group(1)), m.group(2)),
                            stat=m.group(3), period=m.group(4),
                            step=m.group(5))
                return core
            m = self._core_plain.fullmatch(rest)
            if m:
                core.update(step=m.group(1), stat=m.group(2),
                            period=m.group(3))
                return core
        raise Refused(f"cœur illisible : {body!r}")

    # ── Les règles ──────────────────────────────────────────────────────

    def _check_common_tail(self, f):
        """Le niveau de retour et ses préfixes."""
        prefixes = self.r["prefixes"]
        if f["T"] is not None:
            if f["T"] < 2:
                raise Refused("une période de retour vaut au moins 2 ans")
            bad = [p for p in f["prefixes"]
                   if not prefixes[p].get("return_level")]
            if bad:
                raise Refused(f"{bad[0]}- devant un niveau de retour : seuls "
                              + ", ".join(p + "-" for p in prefixes
                                          if prefixes[p].get("return_level"))
                              + " s'y appliquent")

    def _check_variant(self, f, entry, what):
        kind = entry.get("variant")
        v = f["variant"]
        if not kind:
            if v:
                raise Refused(f"variante sur {what}, qui n'en a pas")
            return
        allowed = entry.get("methods") or entry.get("quantities") or []
        if v is None:
            raise Refused(f"{what} sans sa variante : {what}-{allowed[0]} "
                          "(aucune n'est le membre par défaut)")
        if v not in allowed:
            raise Refused(f"variante {v} de {what} : "
                          + ", ".join(allowed))

    def _check_index(self, f, core):
        f.update(kind="index", core=core)
        entry = self.r["indices"][core]
        if f["T"] is not None:
            raise Refused("niveau de retour d'un indice : une variante "
                          "s'écrit en lettres (KGE-Kling)")
        if f["condition"] or f["share"]:
            raise Refused("condition ou part sur un indice")
        self._check_variant(f, entry, core)
        return f

    def _check_episode_like(self, f, body, entry, what):
        meas = f["measure"]
        if not meas:
            raise Refused(f"{what} se mesure : "
                          + ", ".join(entry["measures"]))
        if meas not in entry["measures"]:
            raise Refused(f"{meas} sur {what} : " + ", ".join(entry["measures"]))
        if f["condition"] or f["duration"] or f["share"]:
            raise Refused(f"{what} porte déjà sa condition")
        self._check_common_tail(f)

    def _check_abbreviation(self, f, body):
        f.update(kind="abbreviation", core=body)
        entry = self.r["abbreviations"][body]
        self._check_episode_like(f, body, entry, body)
        if f["longest"] and f["measure"] == "n":
            raise Refused("nx : le plus long épisode est un seul")
        if f["measure"] == "t" and not f["longest"]:
            raise Refused(f"t sans x sur {body} : le minimum de tous les "
                          f"épisodes est le minimum annuel, t{f['variant']}")
        v = f["variant"]
        if not v:
            raise Refused(f"{body} sans sa définition : {body}-Q10JNA, "
                          f"{body}-QJNA …")
        try:
            vf = self.parse(v)
        except Refused as e:
            raise Refused(f"variante {v} de {body} illisible ({e})") from None
        daily = vf.get("step") == "J" or (vf.get("moving") or (0, ""))[1] == "J"
        if not (vf["kind"] == "core" and vf["stat"] == "N"
                and vf["period"] == "A" and not self._composite(vf)
                and not vf["measure"] and daily
                and vf["quantity"] == entry["quantity"]):
            raise Refused(f"la variante de {body} est le minimum annuel du "
                          f"débit journalier ou d'une moyenne glissante "
                          f"(Q10JNA, QJNA), pas {v}")
        f["variant_facets"] = vf
        return f

    def _check_object(self, f, body):
        f.update(kind="object", core=body)
        entry = self.r["objects"][body]
        if f["longest"]:
            raise Refused(f"x sur {body}, qui porte sa sélection")
        self._check_episode_like(f, body, entry, body)
        self._check_variant(f, entry, body)
        return f

    def _check_core(self, f, core):
        f.update(kind="core", **core)
        r = self.r
        q = r["quantities"][core["quantity"]]
        step, stat, meas = f["step"], f["stat"], f["measure"]
        moving = f["moving"]
        cond, window, split = f["condition"], f["window"], f["split"]
        self._check_variant(f, q, core["quantity"])
        self._check_common_tail(f)

        # Le pas de temps et la statistique
        if stat and step is None and moving is None:
            raise Refused("statistique sans le pas de temps de sa série "
                          "(QJNA, QMNA)")
        if step == "A" and stat:
            raise Refused("statistique sur un pas de temps annuel")
        if f["period"] and r["statistic_periods"][f["period"]].get(
                "needs_subdaily"):
            subdaily = step in ("I", "H") or (moving and moving[1] == "H")
            if not subdaily:
                raise Refused("statistique du jour sur une série qui n'est "
                              "pas infra-journalière")
        if moving and moving[0] < 2:
            raise Refused(f"moyenne glissante sur un pas : c'est "
                          f"{core['quantity']}{moving[1]}")
        if step == "S" and not (window or split == "season"):
            raise Refused("pas de temps saisonnier sans saison nommée")
        if step == "S" and window in self._months:
            raise Refused(f"pas de temps saisonnier sur un mois : c'est "
                          f"{core['quantity']}M_{window}")
        if step == "S" and window and window not in self._calendar_seasons:
            raise Refused(f"pas de temps saisonnier sur la fenêtre {window}, "
                          f"qui restreint l'année : {core['quantity']}A_{window}")
        single = (step == "S" and (window or split)) or (
            step == "M" and (split == "month" or window in self._months))
        if stat and single:
            raise Refused("statistique sur un seul bloc : c'est la série "
                          "elle-même")
        if step == "A" and window in self._months:
            raise Refused("pas de temps annuel restreint à un mois : écrire "
                          "QM_jan")
        if step == "A" and window in self._calendar_seasons:
            raise Refused("pas de temps annuel restreint à une saison : "
                          "écrire QS_DJF, dtxRS_lt1mm_DJF")
        if step == "A" and split in ("month", "season"):
            raise Refused("pas de temps annuel éclaté : écrire M ou S "
                          "(dtxRM_lt1mm_month)")

        # Les quantiles
        if f["quantile"] is not None:
            n = f["quantile"]
            if n == 0:
                raise Refused("quantile 0 : c'est un minimum ou un maximum")
            if n == 50 and split:
                raise Refused(f"médiane d'un régime : écrire median-"
                              f"{core['quantity']}J_{split}")
            if meas:
                raise Refused(f"mesure sur un quantile : écrire "
                              f"{meas}{core['quantity']}A_gt"
                              f"{core['quantity']}{n:02d}p")
        if (step == "J" and not stat and not moving and "median" in
                f["prefixes"] and not split and not window):
            raise Refused("médiane des valeurs journalières : c'est le "
                          "quantile Q50p")

        # Les conditions portent sur les valeurs de chaque jour, la lettre
        # de pas de temps dit le grain du résultat (règle du grain).
        if cond:
            self._check_threshold(core["quantity"], q, cond)
            daily = (step in ("I", "H", "J") and not stat) or (
                moving and not step and not stat)
            if daily:
                raise Refused("condition sur une série : la condition porte "
                              "sur les jours, le cœur dit le grain "
                              "(dtRA_ge20mm)")
            if stat and not (meas == "t" and f["longest"]):
                raise Refused("condition sur une statistique")
            if not meas and step is None and f["quantile"] is None:
                raise Refused("condition sans mesure ni agrégat")

        # La mesure, ce qu'elle exige
        if meas:
            self._check_measure(f, q)
        elif f["longest"]:
            raise Refused("x sans mesure")
        if f["share"] and meas not in ("t", "dt"):
            raise Refused("une part du volume se date : tBFA-Wal_50p")

        # Le niveau de retour se prend sur une valeur par an
        if f["T"] is not None:
            annual = step == "A" or (stat and f["period"] == "A")
            if not annual:
                raise Refused("un niveau de retour se prend sur une valeur "
                              "par an")
        self._check_long_form(f)
        return f

    def _check_threshold(self, quantity, q, cond):
        value = cond["value"]
        units = self.r["threshold_units"]
        if value == "0":
            token = [t for t, u in units.items() if u["unit"] == q["unit"]]
            if token:
                raise Refused(f"zéro sur {quantity}, qui a une unité de seuil : "
                              f"écrire 0{token[0]}")
        m = re.fullmatch(r"m?\d+(" + _alt(units) + r")", value)
        if m:
            unit = units[m.group(1)]["unit"]
            if q["unit"] != unit:
                raise Refused(f"seuil en {unit} sur {quantity}, en {q['unit']}")
            return
        facets = cond["facets"]
        if facets is None:
            return
        tq = facets["quantity"]
        if tq != quantity and tq != q.get("parent"):
            raise Refused(f"seuil {value} d'une autre grandeur que {quantity}")

    def _check_measure(self, f, q):
        r = self.r
        meas = f["measure"]
        entry = r["measures"][meas]
        cond = f["condition"]
        if f["longest"] and not entry.get("longest"):
            raise Refused(f"{meas}{r['longest']['token']} : le plus long "
                          f"épisode ne se prend pas avec {meas}")
        if f["longest"] and not cond:
            raise Refused("x sans condition")
        needs_q = entry.get("quantity")
        if needs_q and not any(q.get("flows") if n == "flows" else
                               q["integration"] == "sum" for n in needs_q):
            name = f["quantity"]
            if needs_q == ["sum"]:
                raise Refused(f"{meas} sur {name}, qui s'intègre par moyenne : "
                              f"c'est {name}{f['step'] or ''}")
            if needs_q == ["flows"]:
                raise Refused(f"{meas} sur {name}, qui ne s'écoule pas")
            raise Refused(f"{meas} sur {name}, qui ne se cumule ni ne s'écoule")
        requires = entry.get("requires")
        if requires:
            ok = (("condition" in requires and cond)
                  or ("share" in requires and f["share"])
                  or ("extreme" in requires and f["stat"] and not cond)
                  or ("extreme" in requires and f["stat"] and f["longest"])
                  or ("parent" in requires and q.get("parent") and not cond))
            if not ok:
                if meas == "t" and cond:
                    raise Refused("t avec une condition : écrire start ou end, "
                                  "ou tx devant une statistique")
                if meas == "t":
                    raise Refused("t sans extrême ni part : la date de quoi ?")
                if meas == "f":
                    raise Refused("f sans condition ni grandeur partielle")
                raise Refused(f"{meas} sans condition ni épisode")
        if f["stat"] and meas != "t":
            raise Refused("mesure sur une statistique : seul t date un extrême")
        daily = f["step"] in ("I", "H", "J") or (f["moving"] and not f["step"])
        if daily and not f["stat"]:
            raise Refused("mesure sur une série : le cœur dit le grain "
                          "(dtRA, fQA)")
        if f["share"]:
            if not q.get("flows") or f["step"] != "A":
                raise Refused("une part du volume annuel écoulé : tBFA-Wal_50p")
            if (meas == "t") != (len(f["share"]) == 1):
                raise Refused("t prend une part, dt en prend deux")
            if len(f["share"]) == 2 and f["share"][0] >= f["share"][1]:
                raise Refused("les deux parts dans l'ordre croissant")
            if cond:
                raise Refused("une part et une condition à la fois")

    # ── Les abréviations ────────────────────────────────────────────────

    def expand(self, name):
        """Forme développée d'un nom à abréviation, ou None."""
        f = self.parse(name)
        if f.get("kind") != "abbreviation" or f["T"] or f["role"]:
            return None
        entry = self.r["abbreviations"][f["core"]]
        vf = f["variant_facets"]
        # la série journalière est sous-entendue devant le grain (QA)
        series = vf["quantity"] + (f"{vf['moving'][0]}{vf['moving'][1]}"
                                   if vf["moving"] else "")
        key = "expansion_t" if f["measure"] == "t" else "expansion"
        text = entry[key].format(
            measure=f["measure"],
            longest=self.r["longest"]["token"] if f["longest"] else "",
            series=series, variant=f["variant"],
            window=f"_{f['window']}" if f["window"] else "")
        return "".join(p + "-" for p in f["prefixes"]) + text

    def _check_long_form(self, f):
        """Refuse la forme développée d'une abréviation : un doublon."""
        cond = f["condition"]
        if not (cond and cond["facets"] and f["measure"]):
            return
        tf = cond["facets"]
        if tf["prefixes"] != ["max"] or tf["stat"] != "N":
            return
        variant = tf["name"][len("max-"):]
        if tf["window"]:
            variant = variant[:-len(tf["window"]) - 1]
        for abbr in self.r["abbreviations"]:
            short = ("".join(p + "-" for p in f["prefixes"]) + f["measure"]
                     + (self.r["longest"]["token"] if f["longest"] else "")
                     + f"{abbr}-{variant}"
                     + (f"_{f['window']}" if f["window"] else ""))
            try:
                long = self.expand(short)
            except Refused:
                continue
            if long == f["name"]:
                raise Refused(f"forme développée de {abbr} : écrire {short}")

    # ── Glose ───────────────────────────────────────────────────────────

    def _value_text(self, cond):
        value = cond["value"]
        r = self.r
        if value == r["threshold_supplied"]:
            return "le seuil fourni"
        if value == "0":
            return "0"
        m = re.fullmatch(r"(m?)(\d+)(" + _alt(r["threshold_units"]) + r")",
                         value)
        if m:
            sign = "−" if m.group(1) else ""
            return f"{sign}{m.group(2)} {r['threshold_units'][m.group(3)]['unit']}"
        return f"[{self.gloss(cond['facets'])}]"

    def gloss(self, f):
        """Glose française tirée des seules facettes."""
        r = self.r
        if f["kind"] == "parameter":
            return r["parameters"][f["name"]]["fr"]
        if f["kind"] == "index":
            text = r["indices"][f["core"]]["fr"]
            if f["variant"]:
                v = f["variant"]
                text += " (" + (r["methods"][v]["fr"] if v in r["methods"]
                                else r["quantities"][v]["fr"]) + ")"
        elif f["kind"] in ("abbreviation", "object"):
            entry = r["abbreviations" if f["kind"] == "abbreviation"
                      else "objects"][f["core"]]
            text = f"{r['measures'][f['measure']]['fr']} "
            if f["measure"] == "t":
                text = f"date du minimum de {f['variant']} "
            text += ("du plus long épisode de " if f["longest"] else "de ")
            text += entry["fr"]
            if f["kind"] == "abbreviation":
                text += f", sous le plus grand des {f['variant']}"
            elif f["variant"]:
                text += f" ({r['methods'][f['variant']]['fr']})"
            text += ", chaque année"
        else:
            text = self._gloss_core(f)
        if f.get("T"):
            text = f"niveau de retour {f['T']} ans de [{text}]"
        if f.get("role"):
            text += f", {r['roles'][f['role']]['fr']}"
        if f.get("window"):
            text += f", {r['windows'][f['window']]['fr']}"
        for p in reversed(f["prefixes"]):
            text = f"{r['prefixes'][p]['fr']} [{text}]"
        if f.get("split"):
            text += f", pour {r['splits'][f['split']]['fr']}"
        return text

    def _gloss_core(self, f):
        r = self.r
        q = r["quantities"][f["quantity"]]
        label, step = q["fr"], f["step"]
        grain = {"A": "chaque année", "M": "chaque mois", "S": "chaque saison",
                 None: "sur la chronique"}
        if f["quantile"] is not None:
            text = f"centile {f['quantile']} de {label} journalier"
            text += f", {grain.get(step, step)}"
        elif f["moving"]:
            how = "moyen" if q["integration"] == "mean" else "cumulé"
            unit = "jours" if f["moving"][1] == "J" else "heures"
            text = f"{label} {how} sur {f['moving'][0]} {unit} glissants"
            if step:
                text += f", {grain.get(step, step)}"
        elif step in ("I", "H", "J"):
            text = f"{label} {r['steps'][step]['fr']}"
        elif step:
            how = "moyen" if q["integration"] == "mean" else "cumul"
            text = f"{label}, {how} {r['steps'][step]['fr']}"
        else:
            text = f"{label}, sur la chronique"
        if f["stat"]:
            text = (f"{r['statistics'][f['stat']]['fr']} "
                    f"{r['statistic_periods'][f['period']]['fr']} du {text}")
        if f["variant"]:
            text += f" ({r['methods'][f['variant']]['fr']})"
        cond = f["condition"]
        days = test = ""
        if cond:
            test = (f"{label} {r['operators'][cond['op']]['symbol']} "
                    f"{self._value_text(cond)}")
            days = f" des jours où {test}"
        meas = f["measure"]
        if meas == "t" and f["share"]:
            text = f"date où {f['share'][0]} % du volume annuel de {label} est écoulé"
        elif meas == "dt" and f["share"]:
            text = (f"jours entre {f['share'][0]} % et {f['share'][1]} % du "
                    f"volume annuel de {label} écoulé")
        elif meas == "t" and f["longest"]:
            text = f"date du {text}, dans le plus long épisode{days}"
        elif meas == "t":
            text = f"date du {text}"
        elif meas == "f" and not cond:
            parent = r["quantities"][q["parent"]]["fr"]
            text = f"part de {parent} sous forme de {label}, {grain.get(step, '')}"
        elif meas:
            ep = " du plus long épisode" if f["longest"] else ""
            of = "" if cond else f" de {label}"
            text = (f"{r['measures'][meas]['fr']}{ep}{of}, "
                    f"{grain.get(step, '')}{',' if days else ''}{days}")
        elif cond:
            text += f", des seuls jours où {test}"
        if f["duration"]:
            text += f", dans des épisodes d'au moins {f['duration'][1]} jours"
        return text

    def read(self, name):
        """Glose, ou la raison du refus."""
        try:
            return True, self.gloss(self.parse(name))
        except Refused as e:
            return False, f"REFUSÉ : {e}"


def overlaps(registry):
    """Les recouvrements du registre (règle 5 de "Ce qu'une machine
    vérifie") : une grandeur qui s'écrit comme une autre suivie d'un pas
    de temps, un nom du registre que la grammaire saurait lire sans lui,
    un jeton de suffixe qui sert à deux places."""
    import copy
    problems = []
    for section in ("quantities", "indices", "abbreviations", "objects"):
        for token in registry[section]:
            without = copy.deepcopy(registry)
            del without[section][token]
            g = Grammar(without)
            for name in _probes(section, token, registry):
                try:
                    g.parse(name)
                except Refused:
                    continue
                problems.append(f"{section}/{token} : {name} se lit sans lui")
                break
    suffixes = {}
    for section in ("windows", "splits", "roles"):
        for token in registry[section]:
            if token in suffixes:
                problems.append(f"{token} dans {suffixes[token]} et {section}")
            suffixes[token] = section
    return problems


def _probes(section, token, registry):
    """Des noms où le jeton paraît, pour voir s'ils se lisent sans lui."""
    entry = registry[section][token]
    variants = entry.get("methods") or entry.get("quantities") or []
    tails = [""] + [f"-{v}" for v in variants]
    if section == "quantities":
        return [token + s + t for s in ("", "J", "A", "M", "JXA")
                for t in tails]
    if section == "indices":
        return [token + t for t in tails]
    measure = next(iter(registry[section][token]["measures"]))
    return [f"{measure}{token}"]


_DEFAULT = None


def default():
    """La grammaire sur le registre du dépôt, chargée une fois."""
    global _DEFAULT
    if _DEFAULT is None:
        _DEFAULT = Grammar()
    return _DEFAULT


def parse(name):
    return default().parse(name)


def read(name):
    return default().read(name)


if __name__ == "__main__":
    for name in sys.argv[1:]:
        print(f"{name:<30} {read(name)[1]}")
