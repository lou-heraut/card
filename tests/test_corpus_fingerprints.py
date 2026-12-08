"""Les valeurs de toutes les fiches, gardées par leurs empreintes.

Le pourquoi et la manière sont dans `tests/fingerprints.py`. Un échec
dit quelle colonne a bougé et de combien : soit c'est une régression,
soit c'est un changement voulu, qui se fige de nouveau
(`python tests/fingerprints.py --write`) et se trace comme tout
changement de sortie.
"""

import pytest

import fingerprints

STORED = fingerprints.load()
CORPUS = fingerprints.card_ids()


@pytest.fixture(scope="module")
def station():
    return fingerprints.data()


def test_chaque_fiche_a_son_empreinte():
    assert set(STORED) == set(CORPUS), (
        f"sans empreinte : {sorted(set(CORPUS) - set(STORED))} ; "
        f"empreinte sans fiche : {sorted(set(STORED) - set(CORPUS))}")


@pytest.mark.parametrize("card_id", CORPUS)
def test_la_fiche_garde_ses_valeurs(card_id, station):
    if card_id not in STORED:
        pytest.skip("sans empreinte, cf. test précédent")
    got = fingerprints.fingerprint(fingerprints.run(card_id, station))
    assert fingerprints.differences(STORED[card_id], got) == []


def test_l_empreinte_voit_un_changement():
    """Une valeur sur 131 qui bouge d'un cent-millième se voit."""
    import pandas as pd
    out = pd.DataFrame({"id": ["S"] * 131, "QA": [float(i) for i in range(131)]})
    before = fingerprints.fingerprint(out)
    out.loc[57, "QA"] += 1e-5
    assert fingerprints.differences(before, fingerprints.fingerprint(out))
    out = out.rename(columns={"QA": "QM"})
    assert any("columns" in d for d in fingerprints.differences(
        before, fingerprints.fingerprint(out)))
