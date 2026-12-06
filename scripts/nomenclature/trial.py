#!/usr/bin/env python3
# Copyright 2026      Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""Épreuve de la grammaire proposée, sur le corpus et au-delà.

    python scripts/nomenclature/trial.py           # le bilan
    python scripts/nomenclature/trial.py --table   # ancien → proposé, glosé
    python scripts/nomenclature/trial.py --beyond  # les noms hors corpus

Trois lectures, décrites dans la section "L'épreuve" de
`dev/plans/2026-12-06_nomenclature.md` :

1. chaque nom du corpus, converti par les règles proposées, doit se
   lire. La conversion suit les recommandations du plan ; une réponse
   différente de Lou se reporte ici, dans `FIXED` ou `convert` ;
2. des noms hors du corpus, choisis pour éprouver l'extension, doivent
   se lire, ou être refusés pour une raison qu'on approuve ;
3. des noms fautifs doivent être refusés.

La table produite n'est pas celle de l'étape 3 : elle n'a ni niveau de
confiance ni décision, elle montre que la grammaire couvre le corpus.
"""

import collections
import re
import sys

from grammar import read
from inventory import corpus, input_names
from card.method import columns_and_entries, output_columns

# Ce qu'une règle simple ne déduit pas. Chaque ligne suit un point du plan.
FIXED = {
    # séries de base et places (le pas de temps s'écrit, rôles _ref/_sim)
    "Q": "QJ", "R": "RJ", "Rl": "RlJ", "Rs": "RsJ", "T": "TJ", "ETP": "ETPJ",
    "Q_obs": "QJ_ref", "Q_sim": "QJ_sim", "R_obs": "RJ_ref",
    "R_sim": "RJ_sim", "T_obs": "TJ_ref", "ET0_obs": "ETPJ_ref",
    # régimes : une réduction par position dans l'année
    "QJ": "mean-QJ_yearday", "QJD": "median-QJ_yearday",
    "QJC10": "mean-VC10_yearday", "QJDC10": "median-VC10_yearday",
    "QM": "mean-QJ_month", "BFA": "mean-BFJ_yearday",
    # fenêtres glissantes : VC reste pour le débit, nJ pour les autres
    "RC5": "R5J", "RCXA1": "RJXA", "RCXA5": "R5JXA",
    # débit de base (Wallingford par défaut), débit rapide
    "BF-LH": "BFJ-LH", "BF-Wal": "BFJ", "BFI-Wal": "BFI",
    "delta-BFI-Wal": "delta-BFI", "dQ": "QrJ", "dQXA": "QrJXA",
    # intermédiaires qui fusionnent, parts, ETP
    "ET0A": "ETPA", "RA-mean": "RA",
    "RAl_ratio": "fRlA", "RAs_ratio": "fRsA",
    "Rl_ratio": "mean-fRlA", "Rs_ratio": "mean-fRsA",
    "RAT_ET0": "RAT_ETP",
}
# Noms locaux : la grammaire ne les lit pas, et c'est voulu.
LOCAL = {"lowLim", "Qlim", "QlimM", "Q_lim", "S", "ref_start", "ref_end",
         "horizon_start", "horizon_end", "period_start", "period_end"}


def convert(old):
    """Nom proposé pour un nom du corpus, hors contexte de fiche."""
    if old in FIXED:
        return FIXED[old]
    if old in LOCAL:
        return old
    n = re.sub(r"^((?:\w+-)*)RSA-mean", r"\1RS", old)
    n = re.sub(r"(^|-)QNA", r"\1QJNA", n)
    for q in ("ETP", "Q", "T", "R"):
        n = re.sub(rf"(^|-){q}([MS])A(l|s)?(?=_|$|-)",
                   lambda m, q=q: f"{m.group(1)}{q}{m.group(3) or ''}{m.group(2)}",
                   n)
    n = re.sub(r"(^|-)RA(l|s)(?=_|$|-)", r"\1R\2A", n)
    n = re.sub(r"^dtR[MS]?A(\d\d)mm(.*)$",
               lambda m: f"dtRJ_ge{int(m.group(1))}mm{m.group(2)}", n)
    n = re.sub(r"^dt(CDD|CWD)[MS]?A(.*)$", r"dt\1\2", n)
    return re.sub(r"_obs(?=_|$)", "_ref", n)


def convert_in_card(col, entry):
    """Les seuils locaux qui sont des variables prennent leur nom."""
    if col == "upLim":
        return "max-" + convert(entry["cols"][0])
    if col == "lowLim" and entry["fn_name"] == "exceedance_quantile":
        return f"Q{round(entry['kwargs']['p'] * 100):02d}"
    return convert(col)


BEYOND = """
QIXA QIXA-100 QINA QIXJ QHXA Q6HXA QJXA_winter QJXA_season QJXA_month
tQJXA_month QMXA QMXA-10 QSNA_JJASO QMNA_month VCN3_month VCN7 VCN7-10 tVCN3
VCX30 QJNA-5 Q95A Q05A_summer Q95 Q05 Q90_month Q10_season min-QJ max-QJ
mean-QJ_yearday median-QJ_yearday Q90_yearday mean-QM_month median-QM_month
mean-QS_season mean-VC30_yearday mean-RJ_yearday mean-TJ_yearday
mean-ETPM_month sd-QA cv-QA cv-QMNA cv-VCN10 alpha-QM_month alpha-QJNA
alpha-TA hyp-alpha-RA alpha-dtCDD delta-mean-QJ_month dtQJ_ltlim
dtQJ_ltlim_summer fQJ_ltlim startQJ_ltlim vQJ_ltlim dtQ10A dtQJ_ltQ90
dtVC10_ltlim dtRJ_ge10mm dtRJ_lt1mm_season TJ TA TxJ TnJ TxA TnA TxJXA TnJNA
TnJXA TxJNA T7JXA dtTxJ_gt25C dtTnJ_lt0C dtTnJ_gt20C mean-TxA delta-TxJXA
TM_month T90pA Tx90pA fTx90pA R95pA RJXA-10 R3JXA RJXA_season RlA RsA fRsA
mean-fRsA RsM_month dtCDD_summer startCDD tCDD ETPJ ETPA ETPS_JJASO mean-ETPA
HJ HIXA TwJ TwJXA dtTwJ_gt25C SWEJ SWEJXA tSWEJXA BFJ-LH BFA-LH
mean-BFJ_yearday QrJ QrJXA tQrJXA BFI QJ_obs QJ_sim QJ_ref RA_ref mean-RA_sim
KGE_season NSE_DJF
""".split()
INVALID = """
QJD QNA QA_jan Q10J Q10JNA VCX1 Q10p T90A Q00 Q50_yearday median-QJ dtQJ_gtQ10
dtQJ QJX QSA mean-alpha-QA mean-QMNA-5 QAXA SM
""".split()


def main():
    rows = {}
    changed_out, changed_inner = set(), set()
    cards = corpus()
    for c in cards:
        outs = set(output_columns(c))
        for v in input_names(c):
            rows.setdefault((v, convert(v)), set()).add(c["id"])
        for p in c["processes"]:
            for col, e in columns_and_entries(p):
                new = convert_in_card(col, e)
                rows.setdefault((col, new), set()).add(c["id"])
                if new != col:
                    (changed_out if col in outs else changed_inner).add(c["id"])

    if "--table" in sys.argv:
        for (old, new), _ in sorted(rows.items()):
            if old != new:
                print(f"{old:<22} {new:<26} {read(new)[1]}")
        return
    if "--beyond" in sys.argv:
        for name in BEYOND + INVALID:
            print(f"{name:<26} {read(name)[1]}")
        return

    olds = {old for old, _ in rows}
    news = collections.defaultdict(set)
    for old, new in rows:
        news[new].add(old)
    unread = [(o, n, read(n)[1]) for o, n in rows
              if n not in LOCAL and not read(n)[0]]
    print(f"Corpus : {len(olds)} noms, {len(rows)} couples ancien/proposé")
    print(f"  changent       {sum(1 for o, n in rows if o != n and o not in LOCAL)}")
    print(f"  restent        {sum(1 for o, n in rows if o == n and o not in LOCAL)}")
    print(f"  locaux         {sum(1 for o, n in rows if o in LOCAL)}")
    print(f"  illisibles     {len(unread)}")
    for u in unread:
        print("   ", *u)
    print(f"  fiches dont une sortie change              {len(changed_out)}")
    print(f"  fiches dont seuls des intermédiaires changent "
          f"{len(changed_inner - changed_out)}")
    print("  noms qui fusionnent : " + "; ".join(
        f"{', '.join(sorted(o))} → {n}" for n, o in sorted(news.items())
        if len(o) > 1))
    beyond_ok = [n for n in BEYOND if read(n)[0]]
    print(f"Hors corpus : {len(BEYOND)} noms, {len(beyond_ok)} lus, refusés : "
          + ", ".join(n for n in BEYOND if not read(n)[0]))
    print(f"Fautifs : {len(INVALID)} noms, lus quand même : "
          + ", ".join(n for n in INVALID if read(n)[0]))


if __name__ == "__main__":
    main()
