"""Une fiche à préfixe recopie la chaîne de sa fiche de base, à l'identique.

Une fiche décrit toute sa procédure (`dev/decisions.md`) : `delta-QMNA_H`
refait chaque étape de `QMNA` avant la sienne. Mesuré le 2026-12-08, 89
fiches à préfixe (`delta-`, `median-`, `mean-`, `alpha-`, `n-`, `rp-`)
ont une fiche de base, et une copie peut s'écarter de sa base sans que
rien ne le signale. Ce test compare chaque copie à sa base, étape par
étape et colonne par colonne. Une copie peut ajouter des étapes après
celles de sa base ; tout autre écart est une exception écrite ici, avec
sa raison, ou un défaut.

Un écart se note `P2.keep` (un champ de l'étape), `P2.QJXA-10` (une
colonne calculée autrement), `P2.-QJXA-10` (une colonne de la base que la
copie ne calcule pas) ou `P2.+Qlim` (une colonne que la copie ajoute).
"""

import re

import pytest

from card.extraction import _DEFAULT_CARD_DIR
from card.loader import load_card

CARDS = {c["id"]: c for c in (load_card(p) for p in
                              sorted(_DEFAULT_CARD_DIR.rglob("*.yaml")))}
PREFIX = re.compile(r"^(delta|median|mean|alpha|n|rp)-(.*?)(_H)?$")

# Les écarts voulus, chacun avec sa raison.
RETURN_LEVEL_BY_PERIOD = ("les niveaux de retour se recalculent par "
                          "période dans les delta-")
EXCEPTIONS = {
    "delta-fBF-LH_H": ({"P2.-fBF-LH", "P2.+delta-fBF-LH"},
                       "l'indice de débit de base se recalcule par période"),
    "delta-fBF-Wal_H": ({"P2.-fBF-Wal", "P2.+delta-fBF-Wal"},
                        "l'indice de débit de base se recalcule par période"),
    "delta-QJXA-10_H": ({"P2.-QJXA-10", "P2.+delta-QJXA-10"},
                        RETURN_LEVEL_BY_PERIOD),
    "delta-Q10JNA-5_H": ({"P3.-Q10JNA-5", "P3.+delta-Q10JNA-5"},
                         RETURN_LEVEL_BY_PERIOD),
    "n-QJXA-10_H": ({"P2.QJXA-10", "P2.keep"},
                    "le seuil de n- est le niveau de retour de la période de "
                    "référence, gardé sur toute la chronique"),
    "n-Q10JNA-5_H": ({"P3.Q10JNA-5", "P3.keep"},
                    "le seuil de n- est le niveau de retour de la période de "
                    "référence, gardé sur toute la chronique"),
    "rp-QMNA": ({"P1.+QlimM", "P2.+Qlim"},
                "les rp- font passer la colonne de seuil"),
    "rp-Q10JNA": ({"P2.+Qlim"}, "les rp- font passer la colonne de seuil"),
    "rp-Q30JNA": ({"P2.+Qlim"}, "les rp- font passer la colonne de seuil"),
    "median-tQ10JNA": ({"P1.max_na_years", "P2.max_na_years"},
                      "deux places de max_na_years dans le corpus, que "
                      "tranchera la passe sur le seuil de lacunes "
                      "(ROADMAP.md, \"Le seuil de lacunes, à repenser\")"),
}


def _entry(e):
    return {k: v for k, v in e.items() if k != "fn"}


def differences(base, copy):
    """Les écarts d'une copie à sa base, étape par étape."""
    out = set()
    for i, pb in enumerate(base["processes"]):
        name = f"P{i + 1}"
        if i >= len(copy["processes"]):
            out.add(f"{name} manque")
            continue
        pc = copy["processes"][i]
        for key in sorted(set(pb) | set(pc)):
            if key not in ("func", "name") and pb.get(key) != pc.get(key):
                out.add(f"{name}.{key}")
        fb = {e["name"]: _entry(e) for e in pb["func"]}
        fc = {e["name"]: _entry(e) for e in pc["func"]}
        for col in fb:
            if col not in fc:
                out.add(f"{name}.-{col}")
            elif fb[col] != fc[col]:
                out.add(f"{name}.{col}")
        out |= {f"{name}.+{col}" for col in fc if col not in fb}
    return out


# Les régimes portent un préfixe, une statistique sur la chronique, sans
# recopier la chaîne d'une fiche. Ceux du jour de l'année réduisent une
# série de base, qui est une entrée et non une fiche. `mean-QM_month`
# calcule encore le régime mensuel en une étape, jusqu'à ce que l'étape B4
# le fasse passer par `QM_month`
# (dev/plans/2026-12-08_nomenclature-application.md).
REGIMES = {"mean-QJ_yearday", "median-QJ_yearday", "mean-Q10J_yearday",
           "median-Q10J_yearday", "mean-QM_month"}
PAIRS = sorted((cid, PREFIX.match(cid).group(2)) for cid in CARDS
               if PREFIX.match(cid) and cid not in REGIMES)


def test_chaque_fiche_a_prefixe_a_sa_base():
    assert REGIMES <= set(CARDS)
    assert len(PAIRS) >= 80
    assert all(base in CARDS for _, base in PAIRS), [
        cid for cid, base in PAIRS if base not in CARDS]


@pytest.mark.parametrize("cid, base", PAIRS, ids=[p[0] for p in PAIRS])
def test_la_copie_suit_sa_base(cid, base):
    found = differences(CARDS[base], CARDS[cid])
    expected = EXCEPTIONS.get(cid, (set(), ""))[0]
    assert found == expected, (
        f"{cid} s'écarte de {base} : {sorted(found)} ; écarts écrits : "
        f"{sorted(expected)}")


def test_chaque_exception_sert():
    """Une exception qui ne correspond plus à aucune paire est à retirer."""
    assert set(EXCEPTIONS) <= {cid for cid, _ in PAIRS}


def test_le_test_voit_un_ecart():
    import copy
    base = CARDS["QA"]
    drifted = copy.deepcopy(CARDS["delta-QA_H"])
    drifted["processes"][0]["max_na_pct"] = 5
    assert differences(base, drifted) == {"P1.max_na_pct"}
