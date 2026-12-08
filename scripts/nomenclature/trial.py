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

`--table` donne la table de l'étape 3 en entier, membres et
intermédiaires compris. Sa confiance et sa source sont données par
familles dans le plan, section "La table de renommage".
"""

import collections
import re
import sys

from grammar import read
from inventory import corpus, input_names
from card.method import columns_and_entries, output_columns

# Ce qu'une règle simple ne déduit pas. Chaque ligne suit une décision du
# plan ("Ce qui est décidé") ou une proposition du 2026-12-08 ("Proposé en
# autonomie"), qui n'est pas encore relue par Lou.
FIXED = {
    # séries de base et places : le pas de temps s'écrit, rôles _obs/_sim
    "Q": "QJ", "R": "RJ", "Rl": "RlJ", "Rs": "RsJ", "T": "TJ", "ETP": "ETPJ",
    "Q_obs": "QJ_obs", "Q_sim": "QJ_sim", "R_obs": "RJ_obs",
    "R_sim": "RJ_sim", "T_obs": "TJ_obs", "ET0_obs": "ETPJ_obs",
    # régimes : une réduction par position dans l'année
    "QJ": "mean-QJ_yearday", "QJD": "median-QJ_yearday",
    "QJC10": "mean-VC10_yearday", "QJDC10": "median-VC10_yearday",
    "QM": "mean-QM_month", "BFA": "mean-BFJ-Wal_yearday",
    # pluie : les codes de l'ETCCDI deviennent des notations
    "RC5": "R5J", "RCXA1": "RJXA", "RCXA5": "R5JXA",
    # parts (f) et intensités (i, proposée)
    "Rl_ratio": "fRl", "Rs_ratio": "fRs",
    "RAl_ratio": "fRlA", "RAs_ratio": "fRsA",
    "RA-mean": "iRA", "RSA-mean": "iRS", "ET0A": "iETPA",
    # débit de base et débit rapide : aucune méthode par défaut
    "BF-Wal": "BFJ-Wal", "BF-LH": "BFJ-LH", "BFM": "BFM-Wal",
    "dQ": "QrJ-Wal", "dQXA": "QrJXA-Wal", "vBF": "vBFA-Wal",
    "startBF": "tBFA-Wal_10p", "centerBF": "tBFA-Wal_50p",
    "endBF": "tBFA-Wal_90p", "dtBF": "dtBFA-Wal_10p90p",
    # l'épisode LF nomme sa définition, centerLF date le minimum, vd
    "startLF": "startLF-VCN10", "endLF": "endLF-VCN10",
    "dtLF": "dtLF-VCN10", "centerLF": "tLF-VCN10", "vLF": "vdLF-VCN10",
    "QNA": "QJNA", "RAT_ET0": "RAT_ETP",
    # Flood lit le débit rapide de Wallingford : aucune méthode par défaut
    "dtFlood": "dtFlood-Wal",
}
# Noms locaux : la grammaire ne les lit pas, et c'est voulu.
LOCAL = {"lowLim", "Qlim", "QlimM", "Q_lim", "S", "ref_start", "ref_end",
         "horizon_start", "horizon_end", "period_start", "period_end"}
_PREFIX = r"((?:(?:mean|median|min|max|alpha|hyp|delta|n|rp)-)*)"
_TAIL = (r"((?:_(?:obs|sim))?(?:_(?:summer|winter|JJASO|DJF|MAM|JJA|SON|"
         r"jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|month|season))?)$")


def _core(c):
    if c in FIXED:
        return FIXED[c]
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
        return f"fQA_gtQ{m.group(1)}"
    return c


def convert(old):
    """Nom proposé pour un nom du corpus, hors contexte de fiche."""
    if old in LOCAL:
        return old
    if old in FIXED:
        return FIXED[old]
    pre, rest = re.match(_PREFIX + r"(.*)$", old).groups()
    tail = re.search(_TAIL, rest).group(1)
    core = rest[:len(rest) - len(tail)]
    return pre + _core(core) + tail


def convert_in_card(col, entry):
    """Les seuils locaux qui sont des variables prennent leur nom."""
    if col == "upLim":
        return "max-" + convert(entry["cols"][0])
    if col == "lowLim" and entry["fn_name"] == "exceedance_quantile":
        return f"Q{round(entry['kwargs']['p'] * 100):02d}"
    return convert(col)


BEYOND = """
QIXA QIXA-100 QINA QIXJ QHXA Q6HXA QJXA_winter QJXA_season QJXA_month
tQJXA_month QMXA QMXA-10 QMNA_JJASO VCN3_month VCN7 VCN7-10 VCX30 QJNA-5
Q95A Q05A_summer Q95 Q05 Q90_month Q10_season min-QJ max-QJ Q90_yearday
median-QM_month mean-VC30_yearday mean-RJ_yearday mean-TJ_yearday
mean-ETPM_month sd-QA cv-QA cv-QMNA alpha-QM_month alpha-QJNA alpha-TA
hyp-alpha-RA alpha-dtxRA_lt1mm dtQA_ltlim dtQA_ltlim_summer fQA_ltlim
startxQA_ltlim vdQA_ltlim vQA_ltlim dtxQA_ltlim-10 dtQA_gtQ10 dtQA_ltQ90
startxQA_ltQ70 startLF-VCN3 dtLF-QJNA fQ_le0 TJ TA TxJ TnJ TxA TnA TxJXA
TnJNA TnJXA_month TxJNA_month T7JXA mean-TxA delta-TxJXA TM_month Tx90pA
Tn10pA R90pA R99pA RJXA-10 R3JXA RJXA_season RJXA_month R5JXA_month RlA RsA
fRsA fRsS_DJF RsM_month ETPJ ETPA ETPS_JJASO mean-ETPA HJ HIXA TwJ TwJXA
dtTwA_gt25C SWEJ SWEJXA tSWEJXA BFJ-LH BFA-LH vBFA-LH tQA_50p tBFA-Wal_50p
dtBFA-LH_10p90p QrJ-Wal tQrJXA-Wal BFI-LH BFM-Wal QJ_obs QJ_sim RA_obs
mean-RA_sim KGE_season NSE_DJF
dtTnA_lt0C dtTxA_lt0C dtTxA_gt25C dtTnA_gt20C dtTxA_ge30C dtTnA_ltm2C
dtRA_ge1mm dtRA_ge10mm dtRM_ge20mm_month dtxRA_lt1mm dtxRA_ge1mm
dtxRS_lt1mm_season fRA_ge1mm fTxA_gtTx90p fTnA_ltTn10p fTxA_gtTx50p
dtRA_gtR99p RA_gtR95p RA_ge1mm cRA_gtR95p cRA_gtR90pA iRA iRA_ge1mm
iRS_season iETPA vdTA_lt17C vdTA_gt18C R95p_ge1mm Tx90p_yearday TrA TrM
dtTxA_gtTx90p_ge6J dtTnA_ltTn10p_ge6J startTnA_lt0C endTnA_lt0C dtGS
dtFlood-LH RJXA_month
""".split()
INVALID = """
QJD QNA QA_jan Q10J Q10JNA VCX1 Q10p T90A Q00 Q50_yearday median-QJ dtQJ
QJX QS mean-alpha-QA mean-QMNA-5 QAXA SM QJ_ref fBFA-Wal BF_ratio Rl_ratio
fQ01A dtQ10A fTx90pA dtCDD tCDD startLF BFJ BFI dtRJ_ge20mm dtRA20mm
fRJ_ge1mm tRA_ge1mm txRA_lt1mm fxRA_lt1mm vTA_gt25C dtRA_ge20C dtTA_ge5mm
fTxA_gt90p cTA_gt25C iQA RA_gtQ90 dtxRA tBFA-Wal_10p90p dtBFA-Wal_50p
GS QrJ dtFlood tQJ RA_DJF dtxRA_lt1mm_DJF fQA_gtQ01_DJF
dtxRA_lt1mm_month QJXJ cRA_gtR95p_ge1mm dtBFA-Wal_90p10p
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
