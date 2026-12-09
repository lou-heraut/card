"""Tests des aides à la prise en main : rename, affectation automatique,
vérification amont des input_vars, découverte des fiches."""

import numpy as np
import pandas as pd
import pytest

import conftest  # noqa: F401  (chemins card/stase sans installation)
import card
from card import extract, info, list_cards


def _daily(colname="QJ"):
    dates = pd.date_range("2000-01-01", "2009-12-31", freq="D")
    q = np.random.default_rng(0).gamma(2.0, 5.0, len(dates))
    return pd.DataFrame({"date": dates, colname: q, "id": "S1"})


# ── correspondance des colonnes ──────────────────────────────────────────────

def test_rename_maps_columns():
    res = extract(_daily("Qm3s"), cards=["QA"],
                  rename={"Qm3s": "QJ"}, verbose=False)
    assert len(res["data"]["QA"]) > 0


def test_rename_unknown_column_raises():
    with pytest.raises(ValueError, match="introuvables"):
        extract(_daily(), cards=["QA"],
                rename={"debit": "QJ"}, verbose=False)


def test_auto_assign_single_numeric_column():
    with pytest.warns(UserWarning, match="Affectation automatique"):
        res = extract(_daily("Qm3s"), cards=["QA"], verbose=False)
    ref = extract(_daily(), cards=["QA"], verbose=False)
    pd.testing.assert_frame_equal(res["data"]["QA"], ref["data"]["QA"])


def test_missing_input_vars_clear_error():
    data = _daily("Qm3s")
    data["TJ"] = 15.0    # 2 colonnes numériques → pas d'affectation auto
    with pytest.raises(ValueError, match="rename="):
        extract(data, cards=["QA"], verbose=False)


# ── découverte des fiches ────────────────────────────────────────────────────

def test_list_all_filters():
    full = list_cards()
    by_phen = list_cards(phenomenon="basses eaux")
    by_phen_en = list_cards(phenomenon="low flows")
    by_out = list_cards(output="curve")
    by_op = list_cards(statistic="change")
    by_var = list_cards(variable="Q10JNA")
    assert 0 < len(by_phen) < len(full)
    assert len(by_phen) == len(by_phen_en)
    assert set(by_out.variable.str.replace(r"_(p|Q)$", "", regex=True))
    assert 0 < len(by_op) < len(full)
    assert (by_op.statistic_en == "change").all()
    assert 0 < len(by_var) < len(by_phen)
    assert by_var.variable.str.contains("Q10JNA").all()


def test_card_info(capsys):
    meta = info("QA")
    out = capsys.readouterr().out
    assert meta["input_vars"].startswith("QJ [m^{3}.s^{-1}]")
    assert meta["id"] == "QA"
    # info() imprime désormais une FIGURE (la chaîne de calcul et sa
    # fenêtre) et non plus une liste de champs ; le dict, lui, ne change
    # pas et reste ce que consomme le code appelant.
    assert "QA" in out and "nanmean(QJ)" in out and "swh:1:cnt:" in out


def test_card_info_unknown_raises():
    with pytest.raises(FileNotFoundError):
        info("FICHE_INEXISTANTE")


# ── alias hérités du R ───────────────────────────────────────────────────────

def test_r_aliases_still_work():
    assert card.CARD_extraction is card.extract
    assert card.CARD_list_all is card.list_cards
    assert card.CARD_info is card.info
    assert card.CARD_management is card.copy_cards
    # l'ancien paramètre CARD_name= reste accepté et prioritaire
    res = card.CARD_extraction(_daily(), CARD_name=["QA"], verbose=False)
    assert "QA" in res["data"]


def test_vocabulaire_public_pour_construire_une_requete():
    """Un client (formulaire, service web) doit pouvoir proposer les
    valeurs de facette valides au lieu de les deviner."""
    v = card.vocabulary()
    assert {"domain", "phenomenon", "aspect", "season", "output"} <= set(v)
    # la clé est un slug neutre, en et fr sont deux étiquettes à égalité
    assert v["phenomenon"]["low-flows"] == {"en": "low flows",
                                            "fr": "basses eaux"}
    # les phénomènes ajoutés le 2026-07-24 en font partie
    assert "mean-precipitation" in v["phenomenon"]
    v["phenomenon"].pop("low-flows")      # une copie : le registre est protégé
    assert "low-flows" in card.vocabulary()["phenomenon"]


def test_le_slug_du_vocabulaire_est_celui_des_dossiers():
    """Le slug est déclaré, plus dérivé de l'anglais : c'est lui qui nomme
    le dossier, donc reformuler un libellé ne déplace aucune fiche."""
    from card.extraction import _DEFAULT_CARD_DIR
    from card.schema import _slug_of
    assert _slug_of("phenomenon", "low flows") == "low-flows"
    assert _slug_of("phenomenon", "basses eaux") == "low-flows"   # par le fr
    assert _slug_of("purpose", "model performance") == "model-performance"
    assert _slug_of("phenomenon", "pas un concept") is None
    p = next(_DEFAULT_CARD_DIR.rglob("Q10JNA.yaml"))
    assert p.parent.parent.name == "low-flows"


def test_le_slug_annonce_par_le_vocabulaire_filtre_vraiment():
    """Piège à éviter : vocabulary() annonce des slugs comme clés ; s'ils
    ne filtraient pas, un client qui les lit se retrouverait à zéro."""
    v = card.vocabulary()
    for facette, param in (("phenomenon", "phenomenon"), ("output", "output"),
                           ("purpose", "purpose")):
        for slug, labels in v[facette].items():
            par_slug = len(list_cards(**{param: slug}))
            par_en = len(list_cards(**{param: labels["en"]}))
            par_fr = len(list_cards(**{param: labels["fr"]}))
            assert par_slug == par_en == par_fr, (facette, slug,
                                                  par_slug, par_en, par_fr)
