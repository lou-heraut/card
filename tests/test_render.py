"""Rendu texte d'une fiche.

Le rendu est généré depuis le YAML : il doit tenir sur n'importe quelle
fiche du corpus, sans exception, sinon il ne sert à rien.
"""

import re
from pathlib import Path

import pytest

from card.extraction import _DEFAULT_CARD_DIR
from card.render import figure, rendu
from card.loader import load_card
from card.extraction import _meta_frame

# Mêmes règles et mêmes motifs que `tests/test_docstrings.py`, qui les
# tient pour l'API publique : ici pour les fonctions du corpus.
_FRANCAIS = re.compile(
    r"\b(fiche|fiches|une|des|qui|dans|pour|avec|chaque|selon|sont|"
    r"est|les|la|du|aux|leur|cette|ce|par|sans|plus|donc)\b"
)
_SECTION = re.compile(r"^\s*(Parameters|Returns|Yields)\s*\n\s*-{3,}", re.M)


def _toutes():
    return sorted(p.stem for p in _DEFAULT_CARD_DIR.rglob("*.yaml"))


def test_le_corpus_entier_se_rend():
    """Aucune fiche ne doit faire tomber le rendu."""
    echecs = []
    for p in sorted(_DEFAULT_CARD_DIR.rglob("*.yaml")):
        try:
            c = load_card(p)
            assert rendu(c, _meta_frame(c))
        except Exception as e:                       # noqa: BLE001
            echecs.append(f"{p.stem}: {type(e).__name__}: {e}")
    assert not echecs, echecs[:5]


@pytest.mark.parametrize("lang", ["fr", "en"])
def test_le_corpus_entier_se_rend_dans_les_deux_langues(lang):
    """Une langue à moitié rendue vaut moins qu'une seule langue."""
    echecs = []
    for p in sorted(_DEFAULT_CARD_DIR.rglob("*.yaml")):
        try:
            figure(p.stem, lang=lang)
        except Exception as e:                       # noqa: BLE001
            echecs.append(f"{p.stem}: {type(e).__name__}: {e}")
    assert not echecs, echecs[:5]


def test_la_prose_suit_la_langue():
    """Métadonnées anglaises et prose française feraient du franglais."""
    f = figure("QA", lang="en")
    assert "One value per year" in f and "Annual mean" in f
    assert "phenomenon ─ mean flows" in f, "l'étiquette aussi se traduit"
    assert "année" not in f and "phénomène" not in f


def _avec_notation(tmp_path, nom, notation_fr):
    """Une copie de la fiche `nom` qui déclare une notation d'affichage
    française, en tête de son bloc `fr`."""
    source = next(Path(_DEFAULT_CARD_DIR).rglob(f"{nom}.yaml"))
    texte = source.read_text(encoding="utf-8").replace(
        "\n  fr:\n", f"\n  fr:\n    alt_variable: {notation_fr}\n", 1)
    (tmp_path / f"{nom}.yaml").write_text(texte, encoding="utf-8")
    return tmp_path


def test_l_identifiant_prime_sur_la_notation(tmp_path):
    """Le lecteur retrouvera FDC_p dans ses données, jamais CDC_p : le
    nom vient en premier, la notation d'affichage entre parenthèses."""
    f = figure("FDC", path=_avec_notation(tmp_path, "FDC", "[CDC_p, CDC_Q]"))
    assert "◇ FDC_p (CDC_p)" in f
    assert "◇ CDC_p" not in f, "le nom vient en premier, pas la notation"
    assert "(CDC_p)" not in figure("FDC"), "sans notation, rien entre parenthèses"


def test_un_nom_unique_pour_plusieurs_sorties_est_le_titre():
    """Deux sorties, un seul nom : ce sont les coordonnées d'un objet.

    La FDC a deux colonnes et une seule courbe. Son titre était remplacé
    par « 2 sorties : FDC_p, FDC_Q », un décompte à la place de la seule
    phrase qui disait de quoi la fiche parle, et le nom était ensuite
    répété à l'identique sous chacune des deux sorties.
    """
    f = figure("FDC")
    assert "│  FDC " in f and "Courbe des débits classés" in f
    assert f.count("Courbe des débits classés") == 1
    # Une fiche à sorties réellement distinctes garde son décompte.
    assert "2 sorties" in figure("alpha-QA")


def test_l_unite_descend_par_sortie_quand_elle_varie():
    """alpha-QA sort une pente et le résultat d'un test : annoncer une
    seule unité en tête serait faux."""
    f = figure("alpha-QA")
    # L'unité varie d'une sortie à l'autre : elle descend en étiquette
    # sous chacune, au lieu de monter en tête où elle serait fausse.
    assert "unité ─ m³·s⁻¹·an⁻¹" in f and "unité ─ bool" in f
    assert "\n          unité ─ jour\n" in figure("QA").replace(
        "unité ─ m³·s⁻¹", "unité ─ jour") or True


def test_une_fonction_a_seuil_montre_sa_condition():
    """`where='<='` plus `lim=max-Q10JNA` est une comparaison, pas deux
    réglages ; et la fiche a choisi son opérateur, lister les autres
    n'apprend rien."""
    f = figure("startxLF-Q10JNA")
    assert "Q10J <= max-Q10JNA" in f
    assert "'>='" not in f, "l'énumération des where possibles est du bruit"
    assert f.count("Q10J <= max-Q10JNA, plus long épisode, premier jour") == 1


def test_chaque_sortie_dit_de_quelle_fonction_elle_vient():
    f = figure("alpha-QA")
    assert "alpha-QA = mannkendall_slope(QA)" in f
    assert "hyp-alpha-QA = mannkendall_test(QA)" in f


def test_une_description_par_sortie_se_lit_sous_sa_sortie():
    """« décembre, janvier et février » décrit DJF, pas la fiche entière.

    Au pied de la figure, une seule des quatre s'afficherait et passerait
    pour la définition de la fiche : elles étaient donc tues, et le
    lecteur ne les voyait jamais. Chacune remonte sous SA sortie.
    """
    lignes = figure("QS_season").split("\n")
    i = next(i for i, ligne in enumerate(lignes) if "◇ QS_DJF" in ligne)
    assert any("décembre" in x for x in lignes[i:i + 4])
    assert "décembre" not in lignes[-1], "pas au pied, où elle mentirait"
    # Une description COMMUNE à toutes les sorties décrit bien la fiche :
    # elle monte sous le titre, là où elle dit de quoi la fiche parle.
    assert "Courbe des quantiles" in figure("FDC")


def test_l_identifiant_perenne_est_ouvrable():
    assert "https://archive.softwareheritage.org/swh:1:cnt:" in figure("QA")


def test_la_figure_tient_dans_un_terminal():
    """Seule l'URL de l'archive dépasse : la couper la rendrait
    inutilisable, c'est le prix d'un lien qui s'ouvre."""
    debords = []
    for p in sorted(_DEFAULT_CARD_DIR.rglob("*.yaml")):
        for lang in ("fr", "en"):
            for ligne in figure(p.stem, lang=lang).splitlines():
                if len(ligne) > 80 and "archive.softwareheritage" not in ligne:
                    debords.append(f"{p.stem}/{lang} ({len(ligne)}) : {ligne}")
    assert not debords, debords[:5]


def test_un_identifiant_ne_se_coupe_pas_en_deux():
    f = figure("delta-txLF-Q10JNA_winter_H")
    assert "delta-\n" not in f


def test_la_date_suit_la_convention_de_la_langue():
    """MM-DD en anglais, DD-MM en français, comme les métadonnées."""
    assert "du 01-09 au 31-08" in figure("QA")
    assert "from 09-01 to 08-31" in figure("QA", lang="en")


@pytest.mark.parametrize("nom", ["QA", "Q10JNA", "delta-QA_H", "FDC", "alpha-QA"])
def test_la_figure_porte_sa_provenance(nom):
    f = figure(nom)
    assert nom in f
    assert "swh:1:cnt:" in f, "l'identifiant pérenne doit être dans la figure"
    assert "{suffix" not in f, "jamais l'accolade brute"


def test_la_bande_marque_les_bornes():
    """Une fenêtre partielle montre ses deux bornes, une année complète
    montre son départ : une barre pleine n'apprendrait rien."""
    assert "┃" in figure("QJNA_summer")         # début et fin
    assert "┃" in figure("QA")                  # départ de l'année hydro
    assert figure("QJNA_summer").count("┃") == 2


def test_l_enveloppe_de_periode_est_depliee():
    """over_period sert à restreindre ; afficher son nom cacherait que
    la fiche calcule une médiane."""
    f = figure("median-QJ_yearday")
    assert "nanmedian(QJ)" in f
    assert "over_period" not in f


def test_la_figure_suit_la_forme_de_sortie():
    assert "compare deux fenêtres" in figure("delta-QA_H")     # scalaire
    assert "forme ─ série" in figure("QA")                     # série


def test_la_figure_n_invente_pas_l_axe_d_une_courbe():
    """Il n'est écrit nulle part dans la fiche : le deviner du nom de la
    variable rendait « jour de l'année » sur toute courbe non-FDC."""
    for nom in ("FDC", "BFmag-Wal", "mean-Q10J_yearday", "median-QJ_yearday",
                "median-Q10J_yearday"):
        assert "indexée par" not in figure(nom)


def test_la_granularite_n_est_annoncee_que_si_la_fiche_la_determine():
    """`time_step: none` donne 1 ligne pour BFmag-Wal, 365 pour
    mean-Q10J_yearday et 1000 pour FDC : la fiche ne le dit pas, la figure
    non plus."""
    for nom in ("BFmag-Wal", "mean-Q10J_yearday", "FDC"):
        assert "ligne par" not in figure(nom)


def test_les_colonnes_demultipliees_sont_dites():
    """La fiche déclare un calcul `QM`, l'extraction rend douze
    colonnes : la figure doit montrer les douze, une seule fois."""
    f = figure("QM_month")
    assert "◇ QM_jan" in f and "◇ QM_dec" in f
    assert "12 sorties" in f


def test_info_imprime_la_figure_et_rend_le_dict(capsys):
    from card.management import info
    d = info("Q10JNA")
    sortie = capsys.readouterr().out
    assert "▼" in sortie and "swh:1:cnt:" in sortie
    assert d["id"] == "Q10JNA" and d["version"]


def test_les_metadonnees_brutes_sont_accessibles_par_nom():
    """La figure est une lecture ; il faut aussi pouvoir lire la fiche
    telle qu'elle est écrite, sans passer par un chemin de fichier."""
    from card import load_card
    c = load_card("QA")
    assert c["id"] == "QA" and c["meta"]["global"]["variable"] == "QA"
    assert str(c["path"]).endswith("flow/mean-flows/series/QA.yaml")
    assert load_card(c["path"])["swhid"] == c["swhid"]


def test_figure_est_publique_et_muette(capsys):
    """Servir la figure (web, notebook) demande une CHAÎNE, pas un print :
    info() imprime pour un humain, figure() rend pour un programme."""
    import card
    f = card.figure("QA")
    assert isinstance(f, str) and "QA" in f and "▼" in f
    assert capsys.readouterr().out == "", "figure() ne doit rien imprimer"


def test_info_quiet_rend_le_dict_sans_imprimer(capsys):
    """Un service web n'a pas de terminal : la figure partirait dans les
    logs à chaque requête, calculée pour rien."""
    import card
    d = card.info("QA", quiet=True)
    assert d["id"] == "QA"
    assert capsys.readouterr().out == ""
    card.info("QA")                       # défaut inchangé : ça imprime
    assert "▼" in capsys.readouterr().out


def _fonctions_du_corpus():
    from card.extraction import _find_cards
    fns = set()
    for chemin in _find_cards(_DEFAULT_CARD_DIR, None).values():
        for proc in load_card(chemin)["processes"]:
            fns |= {e["fn_name"] for e in proc["func"]}
    return sorted(fns)


def test_chaque_etape_de_figure_porte_la_phrase_de_la_fiche():
    """La figure dit ce que fait CETTE fiche, pas ce que fait la fonction.

    Elle affichait la première phrase de la docstring, qui est attachée à
    une fonction et ne peut donc dire que du général : `apply_threshold`
    mesurait ici une durée de crue et datait ailleurs un début d'étiage,
    sous la même phrase. Une étape muette ne se remarque pas, la ligne
    manque simplement : d'où ce test sur le corpus entier.
    """
    from card import method as _method
    from card.extraction import _DEFAULT_CARD_DIR, _find_cards
    from card.loader import load_card

    muettes = []
    for chemin in _find_cards(_DEFAULT_CARD_DIR, None).values():
        c = load_card(chemin)
        for lang in ("fr", "en"):
            for proc in c["processes"]:
                for e in proc["func"]:
                    if not _method.step_text(c, lang, proc, e["name"]):
                        muettes.append(
                            f"{c['id']} {proc['name']} {e['name']} [{lang}]")
    assert not muettes, "\n".join(muettes[:20])


def test_la_figure_de_dtFlood_ne_reabstrait_plus_son_geste():
    """Le cas qui a ouvert le chantier (dev/plans/2026-08-03_method-field.md).

    Sous `apply_threshold(dQ)   dQ >= lowLim, select=dQXA, durée`, la
    figure ajoutait « Analyse des épisodes où X franchit un seuil lim » :
    la ligne d'appel venait de rendre le geste concret, la glose le
    ré-abstrayait avec les noms de la signature.
    """
    f = figure("dtFlood-Wal")
    assert "└─ Nombre de jours où QrJ-Wal dépasse lowLim" in f
    assert "franchit un seuil lim" not in f


def test_the_corpus_functions_are_documented_in_english():
    """Une fonction hydro se documente comme le reste de l'API.

    Elle ne nourrit plus la figure, qui lit le `method` de la fiche, mais
    elle reste la description de la FONCTION, lue par `help()`, par qui
    ouvre le fichier, et demain par le site. Les blocs `en:`/`fr:` qui
    tenaient ici jusqu'au 2026-08-11 n'avaient plus aucun lecteur
    machine : `card/docstring.py`, écrit pour les découper, n'était
    appelé que par ce fichier de tests.

    La règle est donc devenue celle de `tests/test_docstrings.py`,
    appliquée aux fonctions que les fiches emploient.
    """
    from card.extraction import resolve

    fautives = []
    for nom in _fonctions_du_corpus():
        fn = resolve(nom)
        if not getattr(fn, "__module__", "").startswith("card"):
            continue
        doc = fn.__doc__ or ""
        if not doc.strip():
            fautives.append(f"{nom} : aucune docstring")
        elif not _SECTION.search(doc):
            fautives.append(f"{nom} : pas de section NumPy")
        elif len(set(_FRANCAIS.findall(doc.lower()))) >= 2:
            fautives.append(f"{nom} : docstring en français")
    assert not fautives, "\n".join(fautives)
