#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Épreuve de la grammaire sur le corpus converti.

    python scripts/nomenclature/trial.py           # le bilan
    python scripts/nomenclature/trial.py --table   # ancien → décidé, glosé
    python scripts/nomenclature/trial.py --cards   # identifiants des fiches

Chaque nom du corpus, converti par `conversion.py`, doit se lire. Les
noms hors du corpus et les noms fautifs, qui éprouvent la grammaire, sont
dans `tests/test_nomenclature.py`, où chacun dit ce qu'on attend de lui.
"""

import collections
import sys

from conversion import LOCAL, card_id, corpus_rows
from grammar import read
from inventory import corpus


def main():
    cards = corpus()
    rows, changed_out, changed_inner = corpus_rows(cards)

    if "--table" in sys.argv:
        for (old, new), _ in sorted(rows.items()):
            if old != new:
                print(f"{old:<24} {new:<30} {read(new)[1]}")
        return
    if "--cards" in sys.argv:
        for c in cards:
            new = card_id(c)
            if new != c["id"]:
                print(f"{c['id']:<24} {new or '(retirée)'}")
        return

    olds = {old for old, _ in rows}
    news = collections.defaultdict(set)
    for old, new in rows:
        news[new].add(old)
    unread = [(o, n, read(n)[1]) for o, n in rows
              if n not in LOCAL and not read(n)[0]]
    print(f"Corpus : {len(cards)} fiches, {len(olds)} noms, "
          f"{len(rows)} couples ancien/décidé")
    print(f"  changent       {sum(1 for o, n in rows if o != n)}")
    print(f"  restent        {sum(1 for o, n in rows if o == n and o not in LOCAL)}")
    print(f"  locaux         {sum(1 for o, n in rows if o in LOCAL)}")
    print(f"  illisibles     {len(unread)}")
    for u in unread:
        print("   ", *u)
    print(f"  fiches dont une sortie change              {len(changed_out)}")
    print(f"  fiches dont seuls des intermédiaires changent "
          f"{len(changed_inner - changed_out)}")
    print(f"  fiches retirées                            "
          f"{sum(1 for c in cards if card_id(c) is None)}")
    print("  noms qui fusionnent : " + ("; ".join(
        f"{', '.join(sorted(o))} → {n}" for n, o in sorted(news.items())
        if len(o) > 1) or "aucun"))


if __name__ == "__main__":
    main()
