"""La grammaire des noms, son registre, et le corpus qu'elle renomme.

Les règles sont celles de "Ce qui est décidé" dans
`dev/plans/2026-12-06_nomenclature.md`, telles que Lou les a tranchées
le 2026-12-08. L'analyseur est encore un script
(`scripts/nomenclature/grammar.py`), le registre est
`src/card/nomenclature.yaml`. Quatre familles de tests :

- le registre se tient : chaque jeton a ses sens, rien ne se recouvre ;
- des noms qui doivent se lire, hors du corpus pour la plupart, choisis
  pour éprouver l'extension (instantané, climat, seuils composés) ;
- des noms fautifs, chacun refusé pour la raison qu'on attend : un refus
  pour une autre raison est un défaut de la grammaire ;
- le corpus converti : chaque nom se lit, un nom désigne un seul calcul,
  et ce que dit le nom s'accorde à l'étape qui le calcule.

Rien ici ne change ce que calcule le paquet. À l'application, ces tests
suivront l'analyseur dans `src/card/`
(`dev/plans/2026-12-08_nomenclature-application.md`, étape B6).
"""

import collections
import copy
import json
import sys
from pathlib import Path

import pytest
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"
                       / "nomenclature"))

import agreement  # noqa: E402
import grammar  # noqa: E402
from card.method import columns_and_entries, output_columns  # noqa: E402
from conversion import GROUPS, LOCAL, card_id, convert, corpus_rows  # noqa: E402
from inventory import corpus, signatures  # noqa: E402

G = grammar.default()
REGISTRY = yaml.safe_load(grammar.REGISTRY.read_text(encoding="utf-8"))
CARDS = corpus()
ROWS, CHANGED_OUT, _ = corpus_rows(CARDS)


# ── Le registre ─────────────────────────────────────────────────────────

LABELLED = ("quantities", "steps", "statistics", "statistic_periods",
            "measures", "prefixes", "operators", "threshold_units",
            "abbreviations", "objects", "windows", "splits", "roles",
            "methods", "indices", "parameters", "base_series")


@pytest.mark.parametrize("section", LABELLED)
def test_chaque_jeton_a_ses_deux_sens(section):
    sans = [t for t, e in REGISTRY[section].items()
            if not (e.get("fr") and e.get("en"))]
    assert not sans, f"{section} : sans libellé fr et en : {sans}"


# L'indice BFM, la magnitude du débit de base, se lit aussi comme le débit
# de base mensuel quand il prend sa méthode (BFM-Wal). Relevé par la
# relecture indépendante du 2026-12-08, remonté à Lou
# (dev/plans/2026-12-08_nomenclature-application.md, "Doutes").
KNOWN_OVERLAPS = {"quantities/BF : BFM-Wal se lit sans lui",
                  "indices/BFM : BFM-Wal se lit sans lui"}


def test_le_registre_ne_se_recouvre_pas():
    assert set(grammar.overlaps(REGISTRY)) == KNOWN_OVERLAPS


def test_un_recouvrement_se_voit():
    """La règle 5 : l'humidité du sol SM se lirait S puis M si une
    grandeur S entrait au registre. Le contrôle doit le voir."""
    r = copy.deepcopy(REGISTRY)
    r["quantities"]["S"] = dict(r["quantities"]["Q"])
    r["quantities"]["SM"] = dict(r["quantities"]["Q"])
    assert any("SM" in p for p in grammar.overlaps(r))
    r = copy.deepcopy(REGISTRY)
    r["indices"]["QJXA"] = {"fr": "x", "en": "x"}
    assert any("indices/QJXA" in p for p in grammar.overlaps(r))


def test_les_renvois_du_registre_existent():
    r = REGISTRY
    for q, e in r["quantities"].items():
        assert e["integration"] in ("mean", "sum"), q
        assert e.get("parent") in (None, *r["quantities"]), q
        assert set(e.get("methods", [])) <= set(r["methods"]), q
        assert e.get("variant") in (None, "method"), q
    for section in ("indices", "objects"):
        for t, e in r[section].items():
            assert set(e.get("methods", [])) <= set(r["methods"]), t
            assert set(e.get("quantities", [])) <= set(r["quantities"]), t
            assert bool(e.get("variant")) == bool(
                e.get("methods") or e.get("quantities")), t
    for section in ("abbreviations", "objects"):
        for t, e in r[section].items():
            assert set(e["measures"]) <= set(r["measures"]), t
    for s, e in r["splits"].items():
        assert set(e.get("members", [])) <= set(r["windows"]), s
    for m, e in r["measures"].items():
        assert set(e.get("quantity", [])) <= {"sum", "flows"}, m
        assert set(e.get("requires", [])) <= {
            "condition", "episode", "share", "extreme", "parent"}, m


def test_les_series_de_base_se_lisent_au_pas_journalier():
    for name in REGISTRY["base_series"]:
        f = G.parse(name)
        assert f["kind"] == "core" and f["step"] == "J", name
        assert not (f["stat"] or f["measure"] or f["prefixes"]), name


def test_les_parametres_se_lisent_comme_tels():
    for name in REGISTRY["parameters"]:
        assert G.parse(name)["kind"] == "parameter"


def test_un_jeton_nouveau_ne_touche_pas_au_code():
    """La grammaire lit le registre : y ajouter l'équivalent en eau du
    manteau neigeux et la température de l'eau suffit pour les nommer."""
    r = copy.deepcopy(REGISTRY)
    r["quantities"]["SWE"] = {"fr": "équivalent en eau de la neige",
                              "en": "snow water equivalent", "unit": "mm",
                              "integration": "mean"}
    r["quantities"]["Tw"] = {"fr": "température de l'eau",
                             "en": "water temperature", "unit": "°C",
                             "integration": "mean"}
    g = grammar.Grammar(r)
    for name in ("tSWEJXA", "SWEJ", "dtTwA_gt25C", "TwJXA_month"):
        g.parse(name)
    with pytest.raises(grammar.Refused):
        G.parse("tSWEJXA")


# ── Ce qui doit se lire ─────────────────────────────────────────────────

READABLE = """
QIXA QIXA-100 QINA QIXJ QHXA Q6HXA QJXA_winter QJXA_season QJXA_month
tQJXA_month QMXA QMXA-10 QMNA_JJASO Q3JNA_month Q7JNA Q7JNA-10 Q30JXA
QJNA-5 Q95pA Q05pA_summer Q95p Q05p Q10p_month Q90p_season min-QJ max-QJ
Q10p_yearday median-QM_month mean-Q30J_yearday mean-RJ_yearday
mean-TJ_yearday mean-ETPM_month sd-QA cv-QA cv-QMNA alpha-QM_month
alpha-QJNA alpha-TA hyp-alpha-RA alpha-dtxRA_lt1mm dtQA_ltlim
dtQA_ltlim_summer fQA_ltlim startxQA_ltlim vdQA_ltlim vQA_ltlim
dtxQA-10_ltlim dtQA_gtQ90p dtQA_ltQ10p startxQA_ltQ30p dtxQA_ltQ30p
nQA_ltQ30p dtQA_ltQ30p startxLF-Q3JNA dtLF-QJNA endLF-QJNA fQ_le0
TJ TA TxJ TnJ TxA TnA TxJXA TnJNA TnJXA_month TxJNA_month T7JXA mean-TxA
delta-TxJXA TM_month Tx90pA Tn10pA R90pA R99pA RJXA-10 R3JXA RJXA_season
RJXA_month R5JXA_month RlA RsA fRsA fRsS_DJF RsM_month ETPJ ETPA
ETPS_JJASO mean-ETPA BFJ-LH BFA-LH vBFA-LH tQA_50p tBFA-Wal_50p
dtBFA-LH_10p90p QrJ-Wal tQrJXA-Wal fBF-LH fBFA-Wal BFM-Wal QJ_obs QJ_sim
RA_obs mean-RA_sim KGE-Gupta_season NSE_DJF dtTnA_lt0C dtTxA_lt0C
dtTxA_gt25C dtTnA_gt20C dtTxA_ge30C dtTnA_ltm2C dtRA_ge1mm dtRA_ge10mm
dtRM_ge20mm_month dtxRA_lt1mm dtxRA_ge1mm dtxRS_lt1mm_season fRA_ge1mm
fTxA_gtTx90p fTnA_ltTn10p fTxA_gtTx50p dtRA_gtR99p RA_gtR95p RA_ge1mm
cRA_gtR95p cRA_gtR90pA cQA_gtQ90p iRA iRA_ge1mm iRS_season iETPA
vdTA_lt17C vdTA_gt18C R95p_ge1mm Tx90p_yearday TrA TrM startTnA_lt0C
endTnA_lt0C dtGS dtFlood-LH startFlood-Wal
dtTxA_gt(Tx90p_yearday)_ge6J dtTnA_lt(Tn10p_yearday)_ge6J
fTxA_gt(Tx90p_yearday) RA_gt(R95p_ge1mm) dtQA_lt(QMNA-5) dtQA_lt(mean-QA)
nTxA_gt30C_ge3J nRA_lt1mm_ge5J TxA_gt30C_ge3J dtTxS_gt30C_ge3J_JJA
epsilon-R epsilon-T_season RAT-ETP KGE-Kling KGE-Tang KGEsqrt-Tang
startxLF-Q10JNA_summer median-txLF-Q10JNA_winter vdxLF-Q10JNA nLF-Q10JNA
dtLF-Q10JNA dtFlood-Wal Q10J Q10JNA Q10JNA-5 n-Q10JNA-5 max-Q10JNA_summer
mean-Q10J_yearday QM QM_jan QM_month mean-QM_month QS_DJF QS_season
QS_JJASO Q_lim S ref_start horizon_end startxLF-QJNA txLF-QJNA n-QA-5
dtRA_gt0mm QA_summer QM_DJF Q10pM Q10pS_DJF startLF-Q10JNA vdLF-Q10JNA
delta-KGE-Gupta QJXA_jan
""".split()


@pytest.mark.parametrize("name", READABLE)
def test_se_lit(name):
    G.parse(name)


def test_les_listes_n_ont_pas_de_doublon():
    assert len(READABLE) == len(set(READABLE))
    assert not set(READABLE) & set(REFUSED)


# ── Ce qui doit être refusé, et pourquoi ────────────────────────────────

REFUSED = {
    # les anciens noms, que la grammaire ne lit plus
    "QJD": "cœur illisible",
    "QNA": "statistique sans le pas de temps",
    "VC10": "VC n'est plus un jeton",
    "VCN10": "VC n'est plus un jeton",
    "VCX1": "VC n'est plus un jeton",
    "Q90": "s'écrit avec p",
    "Q10": "s'écrit avec p",
    "T90A": "s'écrit avec p",
    "Q00": "s'écrit avec p",
    "fQ01A": "s'écrit avec p",
    "dtQ10A": "s'écrit avec p",
    "dtCDD": "cœur illisible",
    "tCDD": "cœur illisible",
    "centerLF": "cœur illisible",
    "startLF": "sans sa définition",
    "startLF-VCN10": "VC n'est plus un jeton",
    "epsilon_R": "cœur illisible",
    "dtRA20mm": "cœur illisible",
    "Rl_ratio": "_ratio pour une part",
    "BF_ratio": "_ratio pour une part",
    # le pas de temps, la statistique, le grain
    "QA_jan": "restreint à un mois",
    "RA_DJF": "restreint à une saison",
    "dtxRA_lt1mm_DJF": "restreint à une saison",
    "dtxRA_lt1mm_month": "annuel éclaté",
    "QAXA": "statistique sur un pas de temps annuel",
    "QJX": "cœur illisible",
    "QS": "saison nommée",
    "QS_jan": "c'est QM_jan",
    "QS_summer": "restreint l'année",
    "Q10pS": "saison nommée",
    "QJXJ": "infra-journalière",
    "QMNA_month": "seul bloc",
    "QSNA_JJASO": "seul bloc",
    "Q1J": "moyenne glissante sur un pas",
    "SM": "cœur illisible",
    "QJ_ref": "cœur illisible",
    # les quantiles
    "Q00p": "quantile 0",
    "Q50p_yearday": "médiane d'un régime",
    "median-QJ": "quantile Q50p",
    "fTx90pA": "mesure sur un quantile",
    # les variantes, aucune n'étant le membre par défaut
    "BFJ": "sans sa variante",
    "BFI": "sans sa variante",
    "QrJ": "sans sa variante",
    "dtFlood": "sans sa variante",
    "KGE": "sans sa variante",
    "epsilon": "sans sa variante",
    "KGE-Foo": "variante Foo",
    "KGE-2012": "niveau de retour d'un indice",
    "QA-Wal": "variante sur Q",
    "startLF-QJXA": "minimum annuel",
    "startxLF-QMNA": "minimum annuel du débit journalier",
    "startLF-RJNA": "minimum annuel",
    # les préfixes et le niveau de retour
    "mean-alpha-QA": "deux réductions",
    "hyp-QA": "ne s'applique qu'à alpha",
    "mean-QMNA-5": "devant un niveau de retour",
    "alpha-QMNA-5": "devant un niveau de retour",
    "rp-QMNA-5": "devant un niveau de retour",
    "QMNA-1": "au moins 2 ans",
    "n-QJXA": "au-delà d'un niveau de retour",
    "n-KGE-Gupta": "au-delà d'un niveau de retour",
    "QJ-10": "une valeur par an",
    # les mesures et ce qu'elles exigent
    "dtQJ": "dt sans condition",
    "dtxRA": "x sans condition",
    "tQJ": "t sans extrême",
    "tRA_ge1mm": "t avec une condition",
    "txRA_lt1mm": "t avec une condition",
    "fxRA_lt1mm": "ne se prend pas avec f",
    "nxRA_lt1mm": "ne se prend pas avec n",
    "vTA_gt25C": "ne s'écoule pas",
    "cTA_gt25C": "ne se cumule ni ne s'écoule",
    "iQA": "s'intègre par moyenne",
    "fRJ_ge1mm": "condition sur une série",
    "dtRJ_ge20mm": "condition sur une série",
    "tBFA-Wal_10p90p": "t prend une part",
    "dtBFA-Wal_50p": "t prend une part",
    "dtBFA-Wal_90p10p": "ordre croissant",
    "tBFJ-Wal_50p": "mesure sur une série",
    "tBFS-Wal_50p_DJF": "part du volume annuel",
    # les conditions et leurs seuils
    "dtRA_ge20C": "seuil en °C",
    "dtTA_ge5mm": "seuil en mm",
    "fTxA_gt90p": "seuil quantile sans sa grandeur",
    "RA_gtQ90": "seuil Q90 illisible",
    "TA_gtR90p": "d'une autre grandeur",
    "fRA_gtRl90p": "d'une autre grandeur",
    "fQA_gtQ01_DJF": "seuil Q01 illisible",
    "cRA_gtR95p_ge1mm": "deux conditions",
    "fQA_gt(Q99p)": "parenthèses autour d'un seuil simple",
    "dtQA_ltQMNA-5": "entre parenthèses",
    "dtxQA_ltlim-10": "entre parenthèses",
    "dtQA_lt(dtxQA_ltlim)": "sans mesure",
    "dtQA_lt(KGE-Gupta)": "sans mesure",
    "QJXA_gt30C": "seuil en °C",
    "dtQA_lt5": "seuil sans unité",
    "dtRA_ge0.1mm": "seuil décimal",
    "dtRA_gt0": "écrire 0mm",
    "dtTA_lt0": "écrire 0C",
    "QJXA_gtQ10p": "condition sur une statistique",
    "QMNA_ltQ10p": "condition sur une statistique",
    "Q_le0": "condition sans mesure ni agrégat",
    # la durée minimale d'un épisode
    "dtTxA_ge3J_gt30C": "la durée vient après",
    "dtTxA_gt30C_lt3J": "_ge3J",
    "dtTxA_ge3J": "demande une condition",
    # les abréviations et les objets du registre
    "nxLF-Q10JNA": "nx",
    "tLF-Q10JNA": "t sans x sur LF",
    "vLF-Q10JNA": "v sur LF",
    "dtLF-Q10JNA_gtQ10p": "porte déjà sa condition",
    "dtxFlood-Wal": "porte sa sélection",
    "tFlood-Wal": "t sur Flood",
    "GS": "se mesure",
    "startxQ10JA_le(max-Q10JNA_summer)_summer": "forme développée de LF",
    "txQ10JNA_le(max-Q10JNA)": "forme développée de LF",
    "dtQ10JA_le(max-Q10JNA)": "forme développée de LF",
    "startxQA_le(max-QJNA)": "forme développée de LF",
    "txQJNA_le(max-QJNA)": "forme développée de LF",
    # les indices
    "fKGE-Gupta": "cœur illisible",
    "KGE-Gupta_gt0": "condition ou part sur un indice",
    # les fenêtres et les éclatements
    "QM_jan_month": "à la fois",
}


@pytest.mark.parametrize("name", REFUSED)
def test_est_refuse_pour_sa_raison(name):
    with pytest.raises(grammar.Refused) as e:
        G.parse(name)
    assert REFUSED[name] in str(e.value), str(e.value)


def test_bfi_wal_se_lit_desormais_comme_le_debit_instantane():
    """Le faux ami que la nomenclature assume : l'ancien nom de l'indice
    de débit de base se lit, dans la grammaire, comme le débit de base
    instantané. Une table produite avant le renommage porte un BFI-Wal
    qui est fBF-Wal, comme un QJ qui est mean-QJ_yearday."""
    f = G.parse("BFI-Wal")
    assert f["quantity"] == "BF" and f["step"] == "I"


@pytest.mark.parametrize("name, words", [
    ("Q10p", "centile 10"),
    ("Q10pM", "chaque mois"),
    ("QMNA-5", "niveau de retour 5 ans"),
    ("dtxRA_lt1mm", "plus long épisode"),
    ("txLF-Q10JNA", "date du minimum de Q10JNA"),
    ("fRl", "part de précipitations sous forme de précipitations liquides"),
    ("tBFA-Wal_50p", "50 % du volume annuel"),
    ("RA_gt(R95p_ge1mm)", "des seuls jours où précipitations ≥ 1 mm"),
    ("nTxA_gt30C_ge3J", "épisodes d'au moins 3 jours"),
])
def test_la_glose_dit_le_calcul(name, words):
    assert words in G.gloss(G.parse(name))


# ── Le corpus converti ──────────────────────────────────────────────────

CONVERTED = sorted({new for (old, new) in ROWS if old not in LOCAL})


@pytest.mark.parametrize("name", CONVERTED)
def test_chaque_nom_converti_se_lit(name):
    G.parse(name)


def test_un_nom_designe_un_seul_calcul():
    """La signature de l'inventaire, par nom décidé : deux calculs sous
    un même nom feraient mentir l'un des deux."""
    by_name = collections.defaultdict(set)
    for card in CARDS:
        rows = {old: new for (old, new), ids in ROWS.items()
                if card["id"] in ids}
        for col, sig in signatures(card).items():
            if isinstance(sig, list) and col in rows and col not in LOCAL:
                by_name[rows[col]].add(json.dumps(sig, default=str))
    several = {n: len(s) for n, s in by_name.items() if len(s) > 1}
    assert not several, several


def test_les_identifiants_des_fiches():
    """Le nom de ce qu'elle produit, suivi de _H pour une fiche à
    horizon. Les regroupements disparaissent, et aucun identifiant ne
    sert deux fois."""
    ids = {c["id"]: card_id(c) for c in CARDS}
    assert {old for old, new in ids.items() if new is None} == GROUPS
    news = [n for n in ids.values() if n]
    assert len(news) == len(set(news))
    for c in CARDS:
        new = ids[c["id"]]
        if new is None:
            continue
        outs = {convert(o) for o in output_columns(c)}
        base = new[:-2] if new.endswith("_H") else new
        if len(outs) == 1:
            assert base in outs, (c["id"], new, outs)
        if base != "FDC":
            G.parse(base)


@pytest.mark.parametrize("card", CARDS, ids=lambda c: c["id"])
def test_le_nom_s_accorde_au_calcul(card):
    assert agreement.check_card(card) == []


def test_le_controle_d_accord_voit_un_nom_faux():
    """Le contrôle doit trouver un désaccord quand on le lui montre :
    l'opérateur, le seuil, le plus long épisode, le centile, la fenêtre
    glissante, l'intégration."""
    def entry_of(name, col):
        card = next(c for c in CARDS if c["id"] == name)
        for p in card["processes"]:
            for c, e in columns_and_entries(p):
                if c == col:
                    return e, p
        raise KeyError(col)

    cases = [("dtRA20mm", "dtRA20mm", "dtRA_gt20mm"),
             ("dtRA20mm", "dtRA20mm", "dtRA_ge50mm"),
             ("dtRA20mm", "dtRA20mm", "dtxRA_ge20mm"),
             ("dtCDDA", "dtCDDA", "dtRA_lt1mm"),
             ("Q90", "Q90", "Q90p"),
             ("Q01A", "Q01A", "Q01pA"),
             ("VCN10", "VC10", "Q3J"),
             ("RA", "RA", "iRA"),
             ("tVCN10", "tVCN10", "tQ10JXA"),
             ("startBF", "startBF", "tBFA-Wal_90p"),
             ("startBF", "startBF", "tBFA-LH_10p")]
    for name, col, wrong in cases:
        e, p = entry_of(name, col)
        names = {a: convert(a) for _, a in e["pos_args"]
                 if isinstance(a, str)}
        assert agreement.check_column(wrong, e, p, names), (name, wrong)


def test_la_forme_developpee_de_lf_renvoie_a_son_nom():
    """Chaque nom du corpus à LF se développe en une forme que la
    grammaire refuse comme doublon, en renvoyant au nom court."""
    lf = [n for n in CONVERTED if "LF-" in n]
    assert lf
    for name in lf:
        long = G.expand(name)
        assert long is not None, name
        with pytest.raises(grammar.Refused) as e:
            G.parse(long)
        assert f"écrire {name}" in str(e.value), (name, long, str(e.value))


def test_le_renommage_change_ce_qui_est_decide():
    """Repères de la table tenue à la main du plan de nomenclature."""
    expected = {"Q": "QJ", "VCN10": "Q10JNA", "Q90": "Q10p",
                "Q01A": "Q99pA", "fQ01A": "fQA_gtQ99p", "QM": "mean-QM_month",
                "QJ": "mean-QJ_yearday", "QJDC10": "median-Q10J_yearday",
                "centerLF": "txLF-Q10JNA", "vLF": "vdxLF-Q10JNA",
                "startBF": "tBFA-Wal_10p", "dtBF": "dtBFA-Wal_10p90p",
                "BFI-Wal": "fBF-Wal", "RCXA5": "R5JXA",
                "dtCDDA": "dtxRA_lt1mm", "RAl_ratio": "fRlA",
                "RAT_ET0": "RAT-ETP", "KGE": "KGE-Gupta", "QA": "QA",
                "QMNA-5": "QMNA-5", "a-FDC": "a-FDC"}
    for old, new in expected.items():
        assert convert(old) == new, old
