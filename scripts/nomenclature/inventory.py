#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Inventaire des noms du corpus, chacun avec son calcul.

    python scripts/nomenclature/inventory.py

Étape 1 de `dev/plans/2026-12-06_nomenclature.md`. Ce qu'il mesurait le
2026-12-06 est figé dans `dev/audits/2026-12-06_nomenclature.md` ; la
commande donne l'état du jour.

Chaque colonne d'une fiche reçoit une signature : sa fonction, son pas
de temps, sa fenêtre et la signature de ses arguments, en remontant
jusqu'aux entrées. Deux colonnes de même nom et de signatures
différentes sont un nom pour deux calculs ; deux noms d'une même
signature, un calcul pour deux noms.

Ce qui est écarté de la signature, et pourquoi :
- la fenêtre annuelle (`09-01` ou adaptative), que l'exécution remplace
  (`card.extract(sampling_period=...)`). Une fenêtre partielle
  (`_summer`) reste, elle fait partie de la définition ;
- les rôles `_obs` et `_sim`, ramenés à leur grandeur ;
- les paramètres de période (`ref_start`…), qui ne changent pas ce qu'on
  calcule mais sur quoi.

Chantier temporaire : le dossier disparaît quand la nomenclature est
appliquée, ou devient le contrôle du linter.
"""

import collections
import json
from pathlib import Path

from card.loader import load_card
from card.method import columns_and_entries, output_columns

CARDS = Path(__file__).resolve().parents[2] / "src" / "card" / "cards"

ROLE = {"QJ_obs": "QJ", "QJ_sim": "QJ", "RJ_obs": "RJ", "RJ_sim": "RJ",
        "TJ_obs": "TJ", "ETPJ_obs": "ETPJ"}
PERIOD = {"ref_start", "ref_end", "horizon_start", "horizon_end",
          "period_start", "period_end", "date"}


def corpus():
    """Les fiches du corpus, chargées, dans l'ordre des chemins."""
    return [load_card(p) for p in sorted(CARDS.rglob("*.yaml"))]


def input_names(card):
    """Noms des colonnes d'entrée, sans la marque `?` des facultatives."""
    raw = str(card["meta"]["global"].get("input_vars", ""))
    return [v.strip().rstrip("?").strip() for v in raw.split(",") if v.strip()]


def _window(sp):
    if sp is None:
        return None
    if isinstance(sp, (str, dict)):
        return "annual"
    return list(sp)


def signatures(card):
    """{colonne: signature} pour les entrées et chaque colonne produite.

    La signature d'une entrée est son nom (ou sa grandeur, pour un rôle),
    celle d'une colonne produite une liste qui contient celles de ses
    arguments.
    """
    sig = {v: ROLE.get(v, v) for v in input_names(card)}
    for p in card["processes"]:
        produced = {}
        for col, e in columns_and_entries(p):
            args = [sig.get(a, a) if isinstance(a, str) else a
                    for _, a in e["pos_args"]]
            kwargs = sorted(
                (k, sig.get(v, v) if isinstance(v, str) else v)
                for k, v in e["kwargs"].items()
                if not (isinstance(v, str) and v in PERIOD))
            member = col[len(e["name"]):]
            produced[col] = [e["fn_name"], p["time_step"],
                             _window(p["sampling_period"]), args, kwargs,
                             member]
        sig.update(produced)
    return sig


def main():
    cards = corpus()
    roles = collections.defaultdict(set)
    by_name = collections.defaultdict(lambda: collections.defaultdict(set))
    for c in cards:
        outs = set(output_columns(c))
        for v in input_names(c):
            roles[v].add("entrée")
        for p in c["processes"]:
            for col, _ in columns_and_entries(p):
                roles[col].add("sortie" if col in outs else "intermédiaire")
        for name, s in signatures(c).items():
            if isinstance(s, list):
                by_name[name][json.dumps(s, default=str)].add(c["id"])

    print(f"{len(cards)} fiches, {len(roles)} noms distincts")
    for role, n in sorted(collections.Counter(
            " et ".join(sorted(r)) for r in roles.values()).items()):
        print(f"  {role:<28} {n}")

    print("\nUn nom, plusieurs calculs :")
    for name, calc in sorted(by_name.items()):
        if len(calc) > 1:
            print(f"  {name}")
            for s, ids in calc.items():
                print(f"    {len(ids):>3} fiches, dont {sorted(ids)[0]} : {s[:120]}")

    print("\nUn calcul, plusieurs noms :")
    names_of = collections.defaultdict(set)
    for name, calc in by_name.items():
        for s in calc:
            names_of[s].add(name)
    for s, names in sorted(names_of.items(), key=lambda kv: sorted(kv[1])):
        if len(names) > 1:
            print(f"  {', '.join(sorted(names))}")


if __name__ == "__main__":
    main()
