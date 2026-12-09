#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Le corpus prend les noms de la grammaire, à valeurs identiques.

    python scripts/nomenclature/apply_renaming.py          # vérifie
    python scripts/nomenclature/apply_renaming.py --write  # renomme

Étape B3 de `dev/plans/2026-12-08_nomenclature-application.md`. Les noms
viennent de `conversion.py`, fiche par fiche, puisqu'un même nom local
(`upLim`) prend un nom différent selon la fiche. Le script ne s'applique
qu'une fois : sur un corpus déjà renommé, il convertirait de nouveau.

Dans une fiche, ce qui change :
- `id` et le nom du fichier, qui reste dans son dossier ;
- `meta.global.variable` et `meta.global.input_vars` ;
- `method` : ses clés, et les noms de colonne que ses phrases citent ;
- `process` : les clés de `func`, et les colonnes que prend une fonction,
  en argument, en valeur de kwarg, dans une fenêtre adaptative ou dans
  `keep` ;
- `version`, comptée depuis `main`, où rien de la branche n'est publié :
  majeure si le nom d'une sortie change, mineure sinon, et rien de plus
  si la branche l'a déjà montée d'autant. Une fiche née sur la branche
  garde la sienne. La `date` est celle du jour.

Ce qui ne change pas : le nom d'une fonction et celui d'un paramètre, et
les textes `name` et `description`, où les codes établis (`VCN10`)
restent comme notations.

Le texte est réécrit ligne à ligne, sans passer par YAML, pour garder la
mise en forme. Chaque fiche réécrite est relue : son contenu doit être
celui de l'ancienne, renommée en mémoire champ par champ.

Hors des fiches, le script renomme ce qui garde leurs valeurs : les
empreintes (`tests/data/corpus_fingerprints.json`), les résultats de
référence Python (`tests/data/py_golden/`) et leur manifeste. Il écrit la
table des anciens noms de chaque sortie, que lit la comparaison au R,
dont la référence est rangée sous ces noms
(`tests/data/former_names.json`).
"""

import copy
import datetime
import json
import re
import subprocess
import sys

import yaml

from card.loader import load_card
from card.method import _fanout, columns_and_entries, output_columns
from conversion import card_id, convert, convert_in_card
from inventory import CARDS, input_names

ROOT = CARDS.parents[2]
DATA = ROOT / "tests" / "data"
TODAY = datetime.date.today().isoformat()
# Les colonnes d'une sortie qui ne sont pas des variables.
KEYS = ("id", "date", "yearday", "month")
# Les colonnes des données de test, et celle du seuil des fiches `rp-`.
DATA_COLUMNS = ("Q", "Q_obs", "Q_sim", "R", "Rl", "Rs", "R_obs", "R_sim",
                "T", "T_obs", "ETP", "ET0_obs", "Q_lim")


# ── Les noms d'une fiche ────────────────────────────────────────────────

def names_of(card):
    """{ancien: nouveau} pour les entrées, les colonnes et les clés de
    `func` d'une fiche. Une clé démultipliée par `compress` (`QSA`) prend
    le nom dont ses colonnes (`QS_DJF`) sont faites."""
    names = {v: convert(v) for v in input_names(card)}
    for p in card["processes"]:
        for col, e in columns_and_entries(p):
            names[col] = convert_in_card(col, e, card)
        suffixes = _fanout(p)
        for e in p["func"] if suffixes else ():
            key = convert(e["name"])
            for s in suffixes:
                assert names[f"{e['name']}_{s}"] == f"{key}_{s}", (
                    card["id"], e["name"], s)
            names[e["name"]] = key
    news = list(names.values())
    assert len(news) == len(set(news)), (card["id"], names)
    return names


def _pattern(names, values_only=False):
    """Les anciens noms, en mots entiers, les plus longs d'abord. En
    valeur seulement, un nom suivi de `:` est une clé de kwarg (`Q` dans
    `{Q: QA}`), qui nomme un paramètre et ne change pas."""
    olds = sorted((o for o, n in names.items() if o != n), key=len,
                  reverse=True)
    if not olds:
        return None
    alt = "|".join(re.escape(o) for o in olds)
    tail = r"(?![\w-])" + (r"(?!\s*:)" if values_only else "")
    return re.compile(rf"(?<![\w-])({alt}){tail}")


def _sub(pattern, names, text):
    """Tous les noms d'un coup : `Q` devient `QJ` et `QJ` devient
    `mean-QJ_yearday` sans que l'un ne passe par l'autre."""
    if pattern is None:
        return text
    return pattern.sub(lambda m: names[m.group(1)], text)


# ── La version ──────────────────────────────────────────────────────────

def _main_version(path):
    rel = path.relative_to(ROOT).as_posix()
    shown = subprocess.run(["git", "show", f"main:{rel}"], cwd=ROOT,
                           capture_output=True, text=True)
    if shown.returncode != 0:
        return None
    return yaml.safe_load(shown.stdout)["version"]


def _parts(v):
    return tuple(int(x) for x in v.split("."))


def bumped(branch, main, major):
    """La version après le renommage, comptée depuis `main`."""
    if main is None:
        return branch                 # née sur la branche, jamais publiée
    b, m = _parts(branch), _parts(main)
    if major:
        return branch if b[0] > m[0] else f"{m[0] + 1}.0"
    return branch if b[:2] > m[:2] else f"{m[0]}.{m[1] + 1}"


# ── Le texte d'une fiche ────────────────────────────────────────────────

_KEY = re.compile(r"^( *)([\w.-]+):(?: |$)")


def _depth(text):
    """Crochets et accolades ouverts moins fermés, hors des guillemets."""
    text = re.sub(r'"[^"]*"|\'[^\']*\'', "", text)
    return sum(text.count(c) for c in "[{") - sum(text.count(c) for c in "]}")


def _skip_function(value):
    """`[fonction, reste` : le nom de la fonction, puis le reste."""
    m = re.match(r"^(\s*\[\s*[^,\]\s]+)(.*)$", value, re.S)
    return (m.group(1), m.group(2)) if m else ("", value)


def rewrite(text, names, new_id, version):
    """Le texte d'une fiche, renommé. Chaque ligne est rangée sous la clé
    qui la contient, pour ne toucher que les champs qui nomment."""
    every = _pattern(names)
    values = _pattern(names, values_only=True)
    out = []
    stack = []            # (indentation, clé) des blocs ouverts
    depth = 0             # crochets ouverts par les lignes précédentes
    scalar = None         # indentation d'une clé suivie d'un bloc > ou |
    shift = 0             # décalage d'une clé de func renommée
    for line in text.splitlines(keepends=True):
        indent = len(line) - len(line.lstrip(" "))
        if scalar is not None and (indent > scalar or not line.strip()):
            out.append(line)          # texte d'un bloc > ou |, jamais nommé
            continue
        scalar = None
        m = _KEY.match(line) if depth == 0 else None
        if m:
            while stack and stack[-1][0] >= indent:
                stack.pop()
            stack.append((indent, m.group(2)))
            shift = 0
        path = [k for _, k in stack]
        new = line

        if m and path == ["id"]:
            new = f"id: {new_id}\n"
        elif m and path == ["version"]:
            new = f'version: "{version}"\n'
        elif m and path == ["date"]:
            new = f'date: "{TODAY}"\n'
        elif path[:3] in (["meta", "global", "variable"],
                          ["meta", "global", "input_vars"]):
            new = _sub(every, names, line)
        elif path[:1] == ["meta"] and len(path) >= 3 and path[2] == "method":
            if m and len(path) == 5:
                key = names.get(m.group(2), m.group(2))
                rest = line[m.end(2):]
                new = m.group(1) + key + _sub(every, names, rest)
            else:
                new = _sub(every, names, line)
        elif path[:1] == ["process"]:
            if m and path[-1] == "func" and len(path) in (3, 4):
                # `func:` d'un process, ou celle d'une fenêtre adaptative
                head, rest = _skip_function(line[m.end():])
                new = line[:m.end()] + head + _sub(values, names, rest)
            elif m and len(path) == 4 and path[2] == "func":
                key = names.get(m.group(2), m.group(2))
                shift = len(key) - len(m.group(2))
                value = line[m.end():]
                pad = len(value) - len(value.lstrip(" "))
                if pad:               # des valeurs alignées en colonne
                    value = " " * max(pad - shift, 0) + value.lstrip(" ")
                head, rest = _skip_function(value)
                new = (m.group(1) + key + line[m.end(2):m.end()] + head
                       + _sub(values, names, rest))
            elif m:
                new = line[:m.end()] + _sub(values, names, line[m.end():])
            else:
                new = _sub(values, names, line)
                if shift and line.strip():
                    new = " " * max(indent + shift, 8) + new.lstrip(" ")
        if m and re.match(r"^[>|][-+]?\s*$", line[m.end():]):
            scalar = indent
        depth += _depth(line) if depth or not m else _depth(line[m.end():])
        out.append(new)
    return "".join(out)


# ── La relecture ────────────────────────────────────────────────────────

def renamed(doc, names, new_id, version):
    """L'ancienne fiche, renommée en mémoire, champ par champ."""
    d = copy.deepcopy(doc)
    every = _pattern(names)

    def rename(x):
        return names.get(x, x) if isinstance(x, str) else x

    d.update(id=new_id, version=version, date=TODAY)
    g = d["meta"]["global"]
    v = g["variable"]
    g["variable"] = [rename(x) for x in v] if isinstance(v, list) else rename(v)
    g["input_vars"] = _sub(every, names, g["input_vars"])
    for lang in ("en", "fr"):
        method = d["meta"][lang]["method"]
        d["meta"][lang]["method"] = {
            p: {rename(c): _sub(every, names, t) for c, t in cols.items()}
            for p, cols in method.items()}

    def call(entry):
        fn, *args = entry
        return [fn] + [{k: rename(x) for k, x in a.items()}
                       if isinstance(a, dict) else rename(a) for a in args]

    for proc in d["process"].values():
        proc["func"] = {rename(k): call(e) for k, e in proc["func"].items()}
        sp = proc.get("sampling_period")
        if isinstance(sp, dict) and "func" in sp:
            sp["func"] = call(sp["func"])
        if isinstance(proc.get("keep"), list):
            proc["keep"] = [rename(x) for x in proc["keep"]]
    return d


# ── Le corpus ───────────────────────────────────────────────────────────

def plan():
    """[(chemin, nouveau chemin, nouveau texte, noms, anciennes sorties)]."""
    out = []
    for path in sorted(CARDS.rglob("*.yaml")):
        card = load_card(path)
        names = names_of(card)
        new_id = card_id(card)
        outs = output_columns(card)
        major = any(names[o] != o for o in outs)
        version = bumped(card["version"], _main_version(path), major)
        old_text = path.read_text(encoding="utf-8")
        new_text = rewrite(old_text, names, new_id, version)
        expected = renamed(yaml.safe_load(old_text), names, new_id, version)
        assert yaml.safe_load(new_text) == expected, card["id"]
        out.append((path, path.with_name(f"{new_id}.yaml"), new_text,
                    names, card["id"]))
    targets = [new for _, new, *_ in out]
    assert len(targets) == len(set(targets))
    return out


def output_name(col, names):
    """Le nouveau nom d'une colonne de sortie, horizon compris (`_H1`).
    Une fiche qui garde toutes les lignes sans rien agréger (`BF-LH`)
    rend aussi les colonnes des données, que les tests renomment au
    chargement comme les entrées."""
    if col in KEYS:
        return col
    if col in names:
        return names[col]
    if col in DATA_COLUMNS:
        return convert(col)
    base, _, h = col.rpartition("_")
    if re.fullmatch(r"H\d", h) and base in names:
        return f"{names[base]}_{h}"
    raise KeyError(col)


def rename_store(by_old):
    """Les empreintes, sous les nouveaux noms ; et la table des anciens."""
    path = DATA / "corpus_fingerprints.json"
    store = json.loads(path.read_text(encoding="utf-8"))
    new_store, former = {}, {}
    for old_id, fp in store.items():
        new_id, names = by_old[old_id]
        cols = {c: output_name(c, names) for c in fp["columns"]}
        new_store[new_id] = {**fp, "columns": [cols[c] for c in fp["columns"]],
                             "values": {cols[c]: v
                                        for c, v in fp["values"].items()}}
        changed = {n: o for o, n in cols.items() if o != n}
        if changed or new_id != old_id:
            former[new_id] = {"card": old_id, "columns": changed}
    return path, new_store, former


def rename_golden(by_old):
    """Les résultats de référence Python : nom de fichier et en-tête."""
    out = []
    for path in sorted((DATA / "py_golden").glob("*.csv")):
        new_id, names = by_old[path.stem]
        head, _, body = path.read_text(encoding="utf-8").partition("\n")
        cols = [output_name(c, names) for c in head.split(",")]
        out.append((path, path.with_name(f"{new_id}.csv"),
                    ",".join(cols) + "\n" + body))
    return out


def rename_manifest(by_old):
    """Les clés du manifeste des divergences, le texte gardé tel quel."""
    path = DATA / "known_divergences.yaml"
    old = path.read_text(encoding="utf-8")
    lines = []
    for line in old.splitlines(keepends=True):
        m = re.match(r"^([\w.-]+):", line)
        if m:
            line = by_old[m.group(1)][0] + line[m.end(1):]
        lines.append(line)
    new = "".join(lines)
    assert yaml.safe_load(new) == {by_old[k][0]: v
                                   for k, v in yaml.safe_load(old).items()}
    return path, new


def main():
    write = "--write" in sys.argv
    cards = plan()
    by_old = {old_id: (new.stem, names)
              for _, new, _, names, old_id in cards}
    store_path, store, former = rename_store(by_old)
    golden = rename_golden(by_old)
    manifest_path, manifest = rename_manifest(by_old)
    moved = sum(1 for path, new, *_ in cards if new != path)
    print(f"{len(cards)} fiches relues, {moved} changent de nom ; "
          f"{len(store)} empreintes, {len(golden)} résultats de référence, "
          f"{len(former)} fiches dans la table des anciens noms")
    if not write:
        return
    for path, new, text, *_ in cards:
        path.unlink()
        new.write_text(text, encoding="utf-8")
    store_path.write_text(json.dumps(store, indent=1, sort_keys=True,
                                     ensure_ascii=False) + "\n",
                          encoding="utf-8")
    (DATA / "former_names.json").write_text(
        json.dumps(former, indent=1, sort_keys=True, ensure_ascii=False)
        + "\n", encoding="utf-8")
    for path, new, text in golden:
        path.unlink()
        new.write_text(text, encoding="utf-8")
    manifest_path.write_text(manifest, encoding="utf-8")
    print("écrit")


if __name__ == "__main__":
    main()
