# Copyright 2021-2026 Louis Héraut <louis.heraut@inrae.fr>*1
#
# *1 INRAE, UR RiverLy, Villeurbanne, France
#
# This file is part of the card package.
#
# card is free software: you can redistribute it and/or modify it under
# the terms of the license in the LICENSE file of this repository.

"""La famille : les variantes d'un même concept.

Deux variables sont de la même famille quand elles ont les mêmes
composants sémantiques et ne diffèrent que par un PARAMÈTRE. C'est ce que
`skos:broader` exprimera dans l'export, et c'est calculé, jamais déclaré :
tout vient de facettes que la fiche affirme déjà, donc déclarer la famille
aurait ajouté une chose à tenir sans ajouter d'information.

Ce qui est mesuré ici est que la colonne reste ce qu'elle prétend être :
stable sous une reformulation de libellé, insensible aux paramètres de
période, et distincte d'une recherche par sous-chaîne.
"""

import pytest

import card


def test_the_family_gathers_the_variants_of_one_concept():
    """`Q10JNA` a trois frères : `QJNA`, `Q3JNA` et `Q30JNA`.

    `QJNA` est le minimum annuel du débit journalier, donc le cas d'une
    moyenne glissante d'UN jour : il appartient au même concept que
    `Q3JNA`, `Q10JNA` et `Q30JNA`. Chercher `Q10JNA` dans les noms ne le
    trouverait pas, et c'est la raison d'être de cette colonne.
    """
    famille = set(card.list_cards(family_of="Q10JNA")["variable"])
    assert famille == {"QJNA", "Q3JNA", "Q10JNA", "Q30JNA"}


def test_the_family_is_not_a_substring_search():
    """Les deux répondent à des questions différentes, et on les confond.

    `variable="Q10JNA"` est une recherche de texte : elle rend
    `delta-Q10JNA` et `alpha-Q10JNA`, qui sont d'AUTRES concepts, et manque
    `QJNA`.
    """
    par_nom = set(card.list_cards(variable="Q10JNA")["variable"])
    par_famille = set(card.list_cards(family_of="Q10JNA")["variable"])
    assert "delta-Q10JNA" in par_nom and "delta-Q10JNA" not in par_famille
    assert "QJNA" in par_famille and "QJNA" not in par_nom


def test_the_period_parameters_do_not_split_a_family():
    """Une borne fournie par l'appelant n'est pas une grandeur mesurée.

    Les fiches à horizon déclarent `ref_start`, `horizon_end`… dans leurs
    `input_vars`. Les compter dans l'identité séparerait `delta-Q10JNA` de
    ses frères pour une raison qui n'a rien de sémantique, d'où le filtre
    sur `type: date` du registre `inputs.yaml`.
    """
    d = card.list_cards()
    famille = d.loc[d["variable"] == "delta-Q10JNA", "family"].iloc[0]
    assert "horizon" not in famille and "ref_" not in famille


def test_the_family_is_built_from_slugs_not_labels():
    """Un libellé reformulé ne doit pas changer l'identité d'une famille.

    C'est la raison d'être des slugs de `topics.yaml`, et la colonne s'en
    sert plutôt que des étiquettes affichées.
    """
    d = card.list_cards()
    famille = d.loc[d["variable"] == "Q10JNA", "family"].iloc[0]
    assert famille == "flow.low-flows.magnitude.minimum.annual.series.qj"


def test_every_variable_has_a_family():
    """Une variable sans famille serait invisible à `skos:broader`."""
    d = card.list_cards()
    vides = d[d["family"].astype(str).str.strip() == ""]
    assert vides.empty, f"variables sans famille : {list(vides['variable'])}"


def test_family_of_refuses_an_unknown_name():
    """Un nom inconnu doit le dire, pas rendre un tableau vide.

    Une famille vide et une variable inexistante se ressemblent trop.
    """
    with pytest.raises(ValueError, match="aucune variable"):
        card.list_cards(family_of="CETTE_VARIABLE_N_EXISTE_PAS")
