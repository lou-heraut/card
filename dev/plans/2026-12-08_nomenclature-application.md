> **Statut : en cours, ouvert le 2026-12-08.** Les étapes qui appliquent
> la nomenclature décidée dans `dev/plans/2026-12-06_nomenclature.md`
> ("Ce qui est décidé"), dans l'ordre, avec ce qui garde chaque étape.
> **État au 2026-12-14** : phase A faite et poussée sur `main`. Sur la
> branche `nomenclature`, B1, B2, B3 et B5 sont faites et poussées.
> **Reprendre par** B4, puis la suite de "Qui fait quoi d'ici la
> fusion" : aucun doute n'attend Lou avant sa passe de B8.
> Les décisions
> vivent dans le plan de nomenclature et dans `dev/nomenclature.md`,
> révisé à l'étape A5. Ce fichier porte
> l'ordre du travail, ce qu'il a mesuré et les doutes à remonter à Lou.
> Il reste en place une fois terminé, avec son état ici.

# Appliquer la nomenclature

## Ce que Lou a fixé pour l'application (2026-12-08)

- Les fiches qui regroupent des variables (`allLF` et ses six
  déclinaisons, `RA_all`, `RA_ratio`) se retirent avec le renommage, sans
  attendre que l'extraction partage les étapes communes. Le partage vient
  après (`ROADMAP.md`, "Ne rien calculer deux fois"). C'est l'étape qui
  inquiète le plus Lou, pas un préalable. D'ici là, un appel qui demande
  les cinq fiches de l'étiage calcule cinq fois les mêmes étapes.
- L'application se fait sur une branche, `nomenclature`, fusionnée dans
  `main` quand card-api et card4r sont prêts à lire les nouveaux noms. La
  production suit `main` (`CHANGELOG.md`, "Versions, en cinq phrases").
- Claude avance seul et remonte à la fin les doutes qu'il n'a pas pu
  lever. Des tests plus nombreux, même petits, pour couvrir le plus de
  cas possible.

## Les règles de ce travail

1. **Un commit ne fait qu'une sorte de changement.** Des valeurs changent
   sous les anciens noms, ou des noms changent à valeurs identiques, ou
   le format des fiches change sans rien d'autre. C'est ce qui permet de
   prouver chaque étape : un renommage se vérifie en retrouvant les mêmes
   valeurs à travers la table.
2. **Les valeurs de toutes les fiches sont gardées avant le premier
   changement.** Mesuré le 2026-12-08 : les résultats de référence du CI
   ne tiennent que 18 fiches sur 226 (`tests/data/py_golden/`), les
   autres ne sont comparées au paquet R que par un script hors CI
   (`tests/run_py_corpus.py`). Le corpus entier se calcule en 52 s sur
   une station des données de test, pour 785 000 valeurs : trop pour
   des fichiers de référence complets, assez pour des empreintes par
   colonne (étape A7).
3. **`make check` avant chaque commit**, et ce fichier mis à jour dans le
   même commit : la case cochée, ce qui a été mesuré.
4. **Ce qui sera publié est relu par Lou en une passe**, présenté en
   entier : les sens des jetons du registre, les notations d'affichage
   françaises, les libellés réécrits. Jusque-là, ce sont des brouillons
   marqués comme tels.

## Les étapes

### A. Sur `main` : la cohérence des décisions et les gardes

Rien ici ne change ce que calcule le paquet.

- [x] **A1. La feuille de route réparée, ce plan ouvert.** Le commit
  589a466 avait coupé la section des adresses stables au milieu d'un mot.
- [x] **A2. Le registre, `src/card/nomenclature.yaml`.** Le vocabulaire
  de la grammaire, sorti du prototype, avec les sections du point 11. Les
  sens en français et en anglais y sont des brouillons jusqu'à l'étape
  B8. Le paquet ne le lit pas encore.
- [x] **A3. L'analyseur aux décisions du 2026-12-08.**
  `scripts/nomenclature/grammar.py` lit le registre au lieu de listes en
  dur, et suit "Ce que le prototype doit reprendre" du plan de
  nomenclature. Ses tests, `tests/test_nomenclature.py` : chaque nom
  converti du corpus se lit, chaque nom hors corpus se lit, chaque nom
  fautif est refusé pour la raison attendue, et le registre ne se
  recouvre pas. En plus, `scripts/nomenclature/agreement.py` confronte
  chaque nom converti à l'étape qui le calcule (fonction, arguments,
  pas de temps), ce que le linter reprendra en B6.
- [x] **A4. La table régénérée et confrontée** à la table tenue à la main
  du plan de nomenclature. Les écarts sont résolus ou remontés.
- [x] **A5. La norme consolidée.** `dev/nomenclature.md` réécrit : chaque
  règle une fois, sans les strates "Remplacé" du plan, avec ses exemples
  lus par l'analyseur. C'est la vraie vérification de cohérence.
- [x] **A6. Une relecture indépendante** de la norme, par un agent qui ne
  connaît que la norme et la table, à la recherche de contradictions et
  de trous.
- [x] **A7. Les empreintes du corpus.** Pour chaque fiche et chaque
  colonne de sortie : nombre de valeurs, de lacunes, somme, moyenne,
  écart-type, extrêmes, quartiles, sur une station des données de test.
  Un test par fiche. Au renommage, les empreintes se renomment par la
  table et doivent rester égales.
- [x] **A8. Les copies de chaîne gardées par un test** (`ROADMAP.md`,
  "Les copies de chaîne"). Chaque fiche à préfixe comparée à sa fiche de
  base, étape par étape, avec ses exceptions écrites.

### B. Sur la branche `nomenclature` : l'application

- [x] **B1. Les corrections de calcul, sous les anciens noms**, une par
  commit, chacune avec ses références re-figées, sa trace dans
  `dev/r-origin.md` et la version majeure de ses fiches : les dates du
  débit de base devant une lacune
  (`dev/audits/2026-12-08_names-and-computations.md`), puis `vLF` qui
  devient un déficit (`ROADMAP.md`, "Deux libellés"), puis une durée
  qui vaut 0 quand la case a des données et qu'aucun jour ne passe le
  seuil (`apply_threshold`, `src/card/functions/threshold.py`), une date
  restant une lacune.
- [x] **B2. Le format, sans changer un nom.** `variable` passe dans
  `meta.global`, `alt_variable` entre dans `meta.en` et `meta.fr`,
  `meta.global` vient sous `id`, la table de métadonnées porte une
  colonne `variable` (point 13 du plan de nomenclature).
  Comment, arrêté le 2026-12-08 :
  - un script de migration textuelle des 226 fiches, gardé dans
    `scripts/nomenclature/`, qui retire `variable` de `meta.en` et
    `meta.fr`, écrit `meta.global.variable` (la valeur anglaise
    d'aujourd'hui) et remonte le bloc `global` en tête de `meta`. Les
    noms français d'aujourd'hui ne sont pas recopiés (décidé) : aucune
    `alt_variable` n'est écrite ici, les propositions viennent en B8
  - le paquet : `extraction._meta_rows` (colonnes `variable`,
    `alt_variable_en`, `alt_variable_fr`, la notation résolue valant le
    nom en son absence), `schema` (le nom exigé dans `meta.global`, refusé
    dans `meta.en` et `meta.fr`, et les règles d'`alt_variable`),
    `method`, `management` (`list_cards` cherche dans `variable` et
    `alt_variable_*`), `trend`, `render` ; puis `generate_catalog.py`,
    `generate_skos.py` (`skos:altLabel`), `analyse_classification.py`, et
    les tests qui lisent `variable_en`
  - preuve : les empreintes ne bougent pas (les valeurs ne dépendent pas
    des métadonnées), `make check` vert
- [x] **B3. Le renommage, par un script**, à valeurs identiques à travers
  la table : entrées, intermédiaires, sorties, identifiants et chemins
  des fiches, `method`, versions des fiches (majeure si une sortie change
  de nom, mineure sinon).
  Relevé le 2026-12-08 en préparant l'étape, à régler dans cet ordre :
  - **faire B5 avant B3** (recommandé) : retirer les neuf regroupements et
    créer les douze fiches sous les anciens noms, pour que le script de
    renommage n'ait pas à traiter des fiches qui disparaissent. Les
    empreintes des douze fiches nouvelles se prennent sur les colonnes
    qu'elles reprennent d'un regroupement, et doivent leur être égales
  - **le script**, `scripts/nomenclature/apply_renaming.py`, part de
    `conversion.py`, fiche par fiche : `id` et nom du fichier,
    `meta.global.variable`, `input_vars`, les clés de `func` et leurs
    arguments qui nomment une colonne (positionnels, et kwargs comme
    `lim`, `select`, `threshold`, les `Q` et `X` d'`elasticity`, le `func`
    d'une fenêtre adaptative), les clés de `method` et les noms de
    colonne que ses phrases citent (`(VC10)`, `upLim`). Les descriptions
    gardent `VCN10`, devenu une notation. Versions : majeure si le nom
    d'une sortie change, mineure sinon, avec la date
  - **les entrées s'appellent `QJ`, `RJ` …** : tout appelant passe des
    colonnes renommées, ou `rename=`. `inputs.yaml` change ses clés ici,
    et se fond dans `nomenclature.yaml` en B6. Les données de test gardent
    leurs noms d'aujourd'hui, que lit aussi la comparaison au R : les
    tests Python les renomment au chargement, par un seul assistant
  - **la preuve** : les empreintes renommées par la table
    (`tests/data/corpus_fingerprints.json`, clés de fiche et colonnes)
    doivent rester égales ; de même les résultats de référence Python
    (`tests/data/py_golden/`, noms de fichier et colonnes) et les clés
    de `tests/data/known_divergences.yaml`. `tests/run_py_corpus.py` a
    besoin de la table inverse pour trouver les sorties R, rangées sous
    les anciens noms
  - **la liste "à investiguer" de `tests/run_py_corpus.py` ne montre
    plus que ce qui l'est** (accord de Lou le 2026-12-09) : en mode
    `CARD_ROLL_COMPAT=rcpp`, une fiche du manifeste n'est plus marquée
    "RÉGRESSION" contre son résultat Python figé en mode normal ; une
    ligne où un seul côté a une valeur se signale, au lieu d'être
    ignorée (c'est ce qui a caché l'année 1990 de S002, journal du
    2026-12-09) ; les renommages se suivent par la table inverse, ce qui
    compare enfin `mean-RSA_season`
  - **ce qui cite les noms** : `src/card/alignments.yaml` (les notations
    SCHAPI et Sandre se rangent sous les nouveaux noms), les tests qui
    nomment une fiche ou une variable, le README, `docs/`, la légende du
    catalogue (`scripts/generate_catalog.py`), puis catalogue et
    thésaurus régénérés
- [ ] **B4. Les calculs que les nouveaux noms imposent** :
  `mean-Q10J_yearday`, `median-Q10J_yearday`, `mean-QM_month` en douze
  membres.
- [x] **B5. Le retrait des regroupements** et les douze fiches créées.
  Le linter refuse qu'une variable sorte de deux fiches.
- [ ] **B6. Le registre lu par le paquet.** `inputs.yaml` s'y fond,
  l'analyseur passe dans `src/card/`, le linter lit chaque nom. Le
  linter refuse aussi `keep: all` sur la dernière étape d'une fiche
  (`dev/decisions.md`, "Une fiche ne rend que ce qu'elle déclare").
- [ ] **B6 bis. Les adresses préparées sur la branche** (2026-12-14,
  pour que la fusion apporte tout d'un coup) : les étapes 1, 3 et 4 de
  `dev/plans/2026-12-06_stable-identifiers.md`, récrites sur B6, et le
  `.htaccess` de son étape 7, préparé et vérifié avec l'outil de contrôle
  de w3id. La base (étape 6) et la demande à w3id attendent la fusion.
- [ ] **B7. Ce que l'audit du 2026-12-08 demande avec le renommage.**
  Les noms des fonctions, proposés par Claude et validés par Lou le
  2026-12-14, suivent la règle de `dev/renaming.md` (la quantité calculée,
  sans faux ami ni collision avec le vocabulaire du domaine) :
  `snowmelt_volume` devient `baseflow_volume`, `snowmelt_timing`
  `baseflow_volume_date`, `snowmelt_duration` `baseflow_volume_duration`,
  et `runoff_coefficient` devient `ratio_of_sums(a, b)`, générique comme
  `ratio`, puisque ses deux séries ne lui sont pas propres. "fraction"
  est écarté à côté de "baseflow" : *base flow fraction* est un autre nom
  du BFI. Valeurs inchangées, trace dans `dev/renaming.md`. Si la
  séparation passe un jour sur toute la chronique (`ROADMAP.md`, "La
  séparation du débit de base"), les trois fonctions se scindent en
  `baseflow` et une fonction générale, et ces noms disparaissent. Les
  `method` et libellés qui taisent une part du calcul sont réécrits en
  brouillon, pour B8.
- [ ] **B8. La relecture de Lou en une passe**, présentée en entier :
  sens des jetons du registre, notations d'affichage françaises, textes
  réécrits en B7, libellé d'`ETPJ_obs`, textes publiés de "Doutes", et
  la promesse des adresses (étape 5 du plan des adresses).
- [ ] **B9. La livraison** : `dev/renaming.md` reçoit la table,
  `CHANGELOG.md`, les messages à card-api, à card4r et au lab, déposés
  dès B7 (les identifiants ne bougent plus en B8) pour qu'ils avancent
  pendant la relecture. Puis, avec Lou, la fusion dans `main` quand
  card-api et card4r sont prêts, la version le jour même, et les étapes
  6 à 9 du plan des adresses.

### Qui fait quoi d'ici la fusion (2026-12-14)

- **Claude, en autonomie, dans cet ordre** : B4, B6, B6 bis, B7, les
  messages de B9, puis le dossier de B8, prêt à relire.
- **Lou, en une passe** : B8. Aucune autre question ne l'attend avant.
- **Ailleurs** : card-api et card4r suivent les nouveaux noms, chacun
  dans sa session, d'après son message.
- **Lou, le jour de la fusion** : la fusion dans `main`, en même temps
  que card-api, puisque la production suit `main` ; le site mis en ligne
  (`site.yml`, lancé à la main) ; la demande à w3id depuis son compte
  GitHub, avec Jean-Philippe Vidal en second contact. Puis Claude écrit
  au lab, et les mainteneurs de w3id décident à leur rythme.

### Après

Le partage des étapes communes, les versions du KGE : `ROADMAP.md`.

## Doutes à remonter à Lou

Rempli au fil du travail. Un doute levé en chemin sort d'ici et va dans
le journal, avec ce qui l'a levé. Au 2026-12-14, ceux qui restent se
règlent dans la passe de B8.

- **`ETPJ_obs`** : son libellé dans `src/card/inputs.yaml` disait
  "reference evapotranspiration", contredit par le nom. Il dit désormais
  "observed daily potential evapotranspiration", brouillon pour B8.
- **Textes publiés à relire en B8** : la légende du catalogue
  (`scripts/generate_catalog.py`), la section des noms du README,
  `docs/symbols.md` réécrit pour la grammaire, `docs/index.md`.

## Journal

- 2026-12-08 : état des lieux. Les 13 points tranchés, rien d'appliqué,
  `make check` vert (1034 tests). Le prototype suit l'état d'avant la
  relecture de Lou.
- 2026-12-08, A2 à A4. Le registre est écrit, l'analyseur le lit
  (`scripts/nomenclature/grammar.py`), la conversion du corpus est dans
  `scripts/nomenclature/conversion.py`. Mesuré par
  `python scripts/nomenclature/trial.py` : 226 fiches, 505 noms, tous
  lisibles une fois convertis. 188 fiches changent de sortie, 9 de leurs
  seuls intermédiaires, 9 disparaissent. Un seul cas où deux anciens noms
  prennent le même nom, à raison : `Q10` et le seuil local de `fQ10A`
  sont le même calcul, et deviennent `Q90p`. La table produite
  (`trial.py --table`) suit la table tenue à la main du plan de
  nomenclature, famille par famille. Vérifié dans les fiches : les
  jours de pluie comptent `≥ 1 mm`, `≥ 20 mm`, `≥ 50 mm`, les suites
  sèches `< 1 mm`, les humides `≥ 1 mm`, comme le disent les noms.
  `tests/test_nomenclature.py` ajoute 1053 tests, sans allonger la
  suite de façon sensible.
- Ce que l'écriture de l'analyseur a fait apparaître, et comment c'est
  réglé :
  - `BFI-Wal`, l'ancien nom, se lit désormais comme le débit de base
    instantané : le faux ami est le même que `QJ` et `QM`, assumé par la
    décision du 2026-12-08. Le message de la version le dira (B9), et un
    test le documente.
  - `tLF-Q10JNA`, sans `x`, daterait le minimum de tous les épisodes,
    qui est toujours le minimum annuel (le seuil est le plus grand des
    minimums annuels) : une seconde écriture de `tQ10JNA`, refusée.
  - La durée minimale d'un épisode n'accepte que `_ge` : une durée
    "minimale", comme la fenêtre de xclim et le "at least 6 consecutive
    days" du WSDI.
  - `BiasA`, le biais de chaque année dans les fiches `RAT`, n'a pas
    d'écriture : un indice ne prend pas de lettre de grain. Il reste un
    nom local, que la grammaire refuse de lire.
  - Un intermédiaire ne porte le rôle de sa place (`_obs`) que si la
    fiche a deux places de la même grandeur : `iRA` dans `RAT-R`, qui ne
    prend que `RJ_obs`, et `RA_obs` dans `CR`, qui prend aussi `RJ_sim`.
    C'est la pratique du corpus, et la table du plan la suit.
- 2026-12-08, A5. `dev/nomenclature.md` réécrit : chaque règle une fois,
  des sections à titre et non à numéro, R1 à R7 et `relative` gardés
  avec des exemples aux nouveaux noms. Chaque nom cité entre accents
  graves a été lu par l'analyseur : ceux qu'il refuse sont des jetons
  seuls, des codes d'autres référentiels, d'anciens noms, des noms locaux
  ou des exemples cités comme refusés. Aucun exemple faux. Reste au
  catalogue (`scripts/generate_catalog.py`) une légende qui dit comment
  lire un nom : elle suit le corpus, donc se réécrit en B3.
- 2026-12-08, A6. Un agent sur un modèle plus léger, qui ne connaissait
  que la norme, le registre, les décisions et l'analyseur, a relevé
  quinze points. Chacun vérifié avec l'analyseur, puis réglé ainsi :
  - réglés dans l'analyseur et la norme : la forme développée de
    `LF-QJNA` (`startxQA_le(max-QJNA)`), illisible jusque-là, et la
    variante de `LF` limitée aux minimums du débit journalier ou d'une
    moyenne glissante (`QMNA` est refusé, ses épisodes se compteraient en
    mois, et aucune décision ne l'avait retenu) ; `n-` exige un niveau de
    retour ; le zéro s'écrit avec l'unité de seuil de la grandeur quand
    elle en a une (`_gt0mm`, `_lt0C`), nu pour le débit ; le pas
    saisonnier ne prend qu'une saison du calendrier (`QS_jan` est
    `QM_jan`, `QS_summer` est `QA_summer`) ; un centile prend aussi le
    grain `M` ou `S` (`Q10pM`), par la règle du grain ; un seuil sans
    unité ou décimal reçoit un message juste ; le contrôle des
    recouvrements sonde les variantes
  - précisés dans la norme, sans changer de règle : R1 suit la hiérarchie
    d'Oberlin et non l'ordre du nom ; `I` et `H` dans la règle du grain ;
    `start` et `end` sans `x` ; un préfixe sur un indice ; une
    statistique garde sa période `A` sous une fenêtre (`QJXA_jan`) ;
    `mean-QJ_month` est un autre calcul, que le corpus ne garde pas, et
    son nom se lit
  - une règle de Claude, et non de Lou : la période de retour vaut au
    moins 2 ans (à 1 an, la valeur serait atteinte chaque année). Elle
    est écrite avec sa raison.
  - remonté à Lou : `BFM` ("Doutes")
- 2026-12-08, A7. `tests/fingerprints.py` fige les empreintes des 226
  fiches dans `tests/data/corpus_fingerprints.json` (213 ko), et
  `tests/test_corpus_fingerprints.py` les vérifie, une fiche par test, en
  52 s sur la station S001. Tolérance relative 10⁻¹⁰ : un écart d'un
  cent-millième sur une valeur parmi 131 se voit, un test le montre. Les
  fiches `rp-`, qu'aucune référence ne calculait faute de la colonne de
  seuil, reçoivent `Q_lim = 3,5` m³/s, dans la plage des minimums
  annuels de la station (périodes de retour de 15,5, 1,5 et 3,4 ans pour
  `rp-QMNA`, `rp-VCN10`, `rp-VCN30`). En chemin, un défaut de calcul
  ("Doutes", un compte rend une lacune).
- 2026-12-08, A8. `tests/test_chain_copies.py` compare 89 fiches à
  préfixe à leur fiche de base, étape par étape et colonne par colonne.
  78 la recopient à l'identique, dix s'en écartent pour une raison écrite
  (les `delta-` d'un niveau de retour ou du BFI recalculent par période,
  les `n-` prennent le niveau de retour de la période de référence, les
  `rp-` ajoutent la colonne de seuil, `median-tVCN10` place son
  `max_na_years` ailleurs, en attendant la passe sur le seuil de
  lacunes). Le onzième écart, un `is_date` d'étape sans effet dans
  `tVCN10_summer`, est retiré (version 1.0.1), et le linter refuse
  désormais une clé d'étape inconnue. La phase A est terminée : la suite
  compte 2434 tests, contre 1034 le matin.
- 2026-12-08, B1, sur la branche `nomenclature`. Les dates du débit de
  base cumulent les jours connus (`np.nancumsum`), et `deficit_volume`
  rend seuil moins débit sur le plus long épisode. Un test chacune, qui
  échoue sur l'ancien code (pour les dates, l'ancien calcul vidait même
  l'année quand son premier jour manquait). 24 fiches en version
  majeure, datées du jour ; les `method` des douze fiches de `vLF` disent
  le nouveau calcul. Comparé au R, dans le même mode avant et après : la
  famille de `vLF` et les `delta-` des dates s'en écartent désormais, et
  reçoivent leur résultat de référence Python au manifeste ; `startBF`,
  `centerBF`, `endBF` et `dtBF` restent égales au R à plus de 95 %,
  seules leurs années à lacune changent. Les empreintes ne bougent que
  pour ces fiches. Relevé en chemin, sans rapport avec B1 :
  `allLF_summer` s'écartait déjà du R sur `vLF_summer` (6,69 hm³) sans
  figurer au manifeste ; la fiche disparaît en B5. Et
  `tests/data/corpus_report.csv`, versionné, ne correspond pas à un
  passage du jour de `tests/run_py_corpus.py` en mode normal : les dates
  d'`allLF` y sont égales au R, un passage du 2026-12-08 les trouve à un
  jour (mode `CARD_ROLL_COMPAT=rcpp` ou état plus ancien, non vérifié).
  Pour comparer avant et après une correction, lancer le script deux
  fois, dans le même mode, plutôt que de lire ce fichier.
- 2026-12-08, B2. `scripts/nomenclature/migrate_format.py` a déplacé le
  nom des 226 fiches, en vérifiant chacune (même contenu au déplacement
  près). Le paquet, le linter, le catalogue, le thésaurus
  (`skos:altLabel` depuis `alt_variable`) et les tests suivent. Le
  linter refuse un nom dans un bloc de langue et une notation qui
  referait un faux ami, avec un test chaque règle. Les empreintes n'ont
  pas bougé. Aucune version de fiche ne monte ici : le changement de
  format ne touche ni les sorties ni les phrases, et toutes les versions
  montent en B3, sur la même branche, avant toute publication. Les
  figures n'affichent plus le nom français entre parenthèses, faute
  d'`alt_variable`, jusqu'à B8. Hors de card, `variable_en` est lu par
  card-api (`src/card_api/main.py`) et par un test de card4r : à dire
  dans leurs messages (B9).
- 2026-12-08, au soir, les réponses de Lou et ce qui les fonde :
  - **un compte vaut 0** quand la case a des données et qu'aucun jour ne
    passe le seuil, une date reste une lacune. Lou l'accepte si c'est la
    pratique de la climatologie, et elle l'est. L'ETCCDI définit
    `R10mm` comme un nombre de jours et `CDD` comme la plus longue suite
    (https://etccdi.pacificclimate.org/list_27_indices.shtml).
    climdex.pcic, qui calcule ces indices, rend 0 : une somme qui écarte
    les lacunes (`number.days.op.threshold`) et le maximum des longueurs
    de suite (`spell.length.max`, tous deux dans `R/threshold_utils.R`,
    https://github.com/pacificclimate/climdex.pcic). Il ne met une
    lacune que sur une année de plus de 15 jours manquants, ou dont un
    mois en a plus de 3. xclim 1.0.1 aussi : "If there are no runs (but
    the data is valid), returns 0" (`xclim/compute/run_length.py`). Le
    seuil de lacunes de la fiche tient le rôle de ce masque. C'est la
    troisième correction de B1
  - **la méthode du débit de base s'écrit en variante partout où elle
    joue**, `QrJ-Wal` et `dtFlood-Wal` compris, puisque les deux méthodes
    de card sont légitimes. Ce sont les deux que proposent TOSSH (`UKIH`
    et `Lyne_Hollick`, `sig_BaseflowMagnitude.m`) et hsa
    (`baseflow_Gustard`, `baseflow_LyneHollick`). La table les écrivait
    déjà ainsi
  - des quatre règles de Claude relevées en A6 : la période de retour
    d'au moins 2 ans est confirmée, la durée minimale en `_ge` seulement
    et le zéro écrit avec l'unité de seuil sont acceptés. La quatrième,
    la variante de `LF`, reste dans "Doutes"
  - pousser `main` : laissé à Claude, poussé le 2026-12-08 (phase A,
    aucun changement de résultat), après avoir aligné la tolérance des
    empreintes sur celle des résultats de référence, que le CI éprouve
    déjà
- 2026-12-08, B1, la troisième correction. `apply_threshold` rend 0
  pour une durée quand aucun jour n'est retenu et que la case a au moins
  une donnée, une lacune sinon, et une lacune pour une position. Quatre
  tests, dont celui qui figeait la lacune, retourné. Dix-sept fiches en
  version majeure, toutes celles dont une case peut être vide (les
  `dtR*mm*`, `dtCDD*`, `dtCWD*` et les deux `n-`). Les épisodes `LF` et
  `Flood` ne le peuvent pas : le seuil de `LF` est le plus grand des
  minimums annuels, que chaque année atteint, et la crue contient le
  maximum qui la définit. Sur la station S001, neuf fiches bougent, et
  la moyenne de `dtRA50mm` passe de 1 jour par an à 0,08. Comparé au R,
  dans le même mode avant et après, sur les dix-sept : six s'écartent
  désormais (`dtRA50mm`, `dtRMA20mm_month`, `dtRMA50mm_month`,
  `dtRSA20mm_season`, `dtRSA50mm_season`, `n-QJXA-10_H`) et reçoivent
  leur résultat de référence Python au manifeste. `dtRA20mm` et
  `dtRMA01mm_month` passent de l'égalité à plus de 95 % d'égalité. Le
  reste ne bouge pas. Relevé en chemin : `deficit_volume` rend aussi une
  lacune sans épisode, ce qui ne se produit pour aucune fiche
  aujourd'hui, le plus long épisode de `LF` n'étant jamais vide. Et une
  correction de l'entrée B1 ci-dessus : `tests/data/corpus_report.csv`
  n'est pas versionné, `.gitignore` l'écarte. C'est la sortie du dernier
  passage du script, qui le réécrit à chaque fois.
- 2026-12-08, Lou sur la période de retour d'au moins 2 ans : une
  impossibilité scientifique plus qu'une impossibilité de notation, mais
  la règle est générale et ne coûte rien. Elle reste.
- 2026-12-08, en lisant la thèse de Horner : stase range un jour de
  l'année par `dt.day_of_year` et écarte le jour 366, soit le
  31 décembre des années bissextiles, quand sa docstring dit le
  29 février. Message déposé dans
  `../../EXstat_project/stase/dev/messages/2026-12-08_card.md`. Le
  rapport complet de comparaison au R, relancé après la troisième
  correction de B1, ne montre aucune régression : ses onze écarts sont
  ceux des moyennes glissantes à fenêtre paire, déjà connus.
- 2026-12-08, les deux derniers doutes, réglés par Lou :
  - **`BFM` devient `BFmag-Wal`**, la notation de Horner (2020), qui a
    introduit la signature. La thèse, déposée par Lou dans
    `dev/references/` (hors git, comme tout PDF), confirme le calcul de
    card point par point. Elle définit le régime du débit de base comme la
    moyenne inter-annuelle de chaque jour de l'année hydrologique, sans
    lissage, 366e jour omis (section 4.3.1.2, p. 120-121), sur le débit de
    base de Gustard et al. (1992) avec `d = 5` et `k = 0.9`, les réglages
    de card. Elle pose `SBFR.mag = (QBFR.max − QBFR.min) / QBFR.max`
    (section 4.3.2.2, équation 4.11, p. 122), sans citer d'auteur avant
    elle. Dans l'analyse de sensibilité de son modèle, une valeur plus
    forte est liée presque seulement à une vidange plus rapide des eaux
    souterraines (section 5.3.2.3, p. 170). La présentation de l'EGU 2020
    (diapositive 8) et le paquet R de Horner, hsa, calculent la même
    chose. TOSSH, qui ne cite qu'elle, calcule l'écart brut en mm. La
    fiche cite désormais la thèse au lieu de Tallaksen et van Lanen
    (2004), et sa description dit ces faits (version 1.3, texte relu par
    Lou). Le registre, l'analyseur et la table suivent : `BFM-Wal` se lit
    désormais comme le débit de base mensuel, et le registre n'a plus de
    recouvrement connu. `BFmag-Wal` est préféré à `BFm-Wal`, qui ne se
    distinguait du débit de base mensuel que par la casse
  - **la variante de `LF` reste comme elle est.** Aucune fiche n'en a
    besoin, et l'analyseur refuse déjà `LF-QMNA`. Lou ne voit pas l'usage
    d'un tel indicateur et clôt le point, sans changer la règle ni la
    norme
- 2026-12-08, B5. Les douze fiches sont créées à partir du texte de leur
  fiche de base : les dix `delta-` saisonniers de l'étiage reprennent la
  chaîne de `startLF_summer` … `vLF_winter` et l'étape `delta` du
  regroupement, `Rl_ratio` et `Rs_ratio` la moitié de `RA_ratio`.
  Chacune rend exactement la colonne qu'elle reprend, sur la station
  S001 et pour les trois horizons. Les 38 autres colonnes des
  regroupements ont les mêmes empreintes que la fiche seule qui les
  produit : rien n'est perdu. Puis les neuf regroupements sont retirés,
  avec leurs pages de catalogue et leurs résultats de référence. Le
  linter refuse qu'une variable sorte de deux fiches
  (`_check_une_fiche_par_variable`, `src/card/schema.py`), à la place de
  la vérification des libellés partagés, qui n'a plus d'objet. Les
  tests de la figure prennent `alpha-QA` comme fiche à sorties de
  natures différentes, et `startLF` pour la condition d'un seuil. La
  comparaison au R suit les colonnes des regroupements dans leur
  dossier R (`R_SOURCE`, `tests/run_py_corpus.py`) : les étiages
  saisonniers, qui n'avaient jamais été comparés, sont égaux au R en
  mode `rcpp` hors du volume. Les dix `delta-` saisonniers s'écartent
  du R pour S001 d'une constante sur les trois horizons, un écart que
  le regroupement cachait au manifeste. Ils y entrent, avec `vLF_summer`
  et `vLF_winter`, et l'écart va à la feuille de route. Le test des
  copies de chaîne couvre les dix nouvelles fiches sans exception.
- 2026-12-09, l'écart des `delta-` saisonniers au R, expliqué. L'entrée
  B5 le disait sans cause et le situait à S001 : c'est en été S002, en
  hiver S001. Une seule année de la période de référence diffère, que le
  R garde et que Python écarte pour lacunes (l'été 1990 de S002, 14 % de
  jours manquants ; l'hiver 1984-1985 de S001, 2,8 % que la moyenne
  glissante porte au-delà de 3 %). C'est le comptage des lacunes de
  `dev/r-origin.md`. Avec la valeur R de cette année, les huit `delta-`
  de dates et de durées retombent sur le R aux trois horizons. Le motif
  du manifeste le dit, et la section de la feuille de route est retirée.
  "Égales au R année par année" était trop dire : la comparaison ignore
  les lignes où un seul côté a une valeur.
- 2026-12-09, B3, la comparaison au R avant le renommage. En mode
  `CARD_ROLL_COMPAT=rcpp`, les fiches du manifeste sont jugées contre le
  R, et un écart y est une "divergence" : les 25 "RÉGRESSION" de ce mode
  disparaissent, et les trois fiches à fenêtre paire du manifeste
  (`delta-VCN10_summer_H`, `delta-VCN30_summer_H`,
  `delta-tVCN10_summer_H`) y sont égales au R, ce qui confirme leur motif.
  Le rapport compte les lignes d'un seul côté (`r_only`, `py_only`), que
  la synthèse liste hors manifeste : onze variables dans chaque mode,
  dont les étiages saisonniers et leur année écartée. En mode normal, le
  rapport est identique à celui d'avant, statut par statut. Il ne reste
  à examiner, en mode `rcpp`, que `mean-RSA_season`, que le renommage
  règle.
- 2026-12-09, B3, le renommage. `scripts/nomenclature/apply_renaming.py`
  réécrit les 229 fiches ligne à ligne et relit chacune : son contenu
  doit être l'ancienne fiche renommée en mémoire, champ par champ. 191
  changent de nom. Il renomme aussi les empreintes, les résultats de
  référence Python et leur manifeste, et écrit
  `tests/data/former_names.json`, les anciens noms de chaque sortie, que
  lit `tests/run_py_corpus.py` (avec `R_COLUMNS` pour `mean-RSA_season`,
  dont le R garde les colonnes `mean-RA_*`). Les entrées s'appellent
  `QJ`, `RJ` … : `src/card/inputs.yaml` et `src/card/alignments.yaml`
  changent leurs clés, et les tests lisent les données par
  `make_test_data.read()`, qui renomme au chargement. Les empreintes des
  229 fiches sont restées égales, `make check` vert (2487 tests). Les
  tests de la nomenclature lisent désormais les noms du corpus tels
  qu'écrits, `trial.py` est retiré (la table entière se régénère au
  commit 34bf875). Les cinq régimes sortent du test des copies de chaîne
  jusqu'à B4. README, site, catalogue, thésaurus et `CLAUDE.md` suivent.
  La comparaison au R, dans les deux modes, rend le rapport d'avant le
  renommage ligne par ligne à travers la table, et compare pour la
  première fois `mean-RSA_season`, égal au R sur ses quatre saisons.
- 2026-12-14, le doute des versions au renommage, réglé par Lou. Les
  versions se comptent depuis `main`, comme écrit. La `date` d'une fiche
  change avec sa version : c'est le jour de sa dernière modification, et
  le thésaurus la publie désormais en `dcterms:modified` ("Date on which
  the resource was changed", vocabulaire DCMI) au lieu de
  `dcterms:created`. Le test de fraîcheur de `tests/test_skos.py`
  n'ignore plus que la date du vocabulaire, et voit donc une date de
  fiche en retard ; un test refuse toute date de création.
- 2026-12-14, `tests/validate_py.py` retiré, accord de Lou "tant que les
  choses sont proprement testées". Il comparait quatre fiches au R
  (`QA`, `tQJXA`, `dtLF`, `delta-endLF_H`) et ne tournait plus : anciens
  noms, et horizons absents des données. Ses fichiers R,
  `tests/data/R_out/`, étaient identiques à l'octet à ceux de
  `tests/data/R_corpus/`, et `tests/validate_R.R`, qui les écrivait, n'a
  plus de lecteur : les deux partent avec lui. `run_py_corpus.py` sur
  ces quatre fiches, sous leurs noms actuels (`dtxLF-Q10JNA`,
  `delta-endxLF-Q10JNA_H`), les trouve égales au R sur toutes les lignes
  communes, sans ligne d'un seul côté. Hors de ce script, le CI garde les
  résultats de référence Python et les empreintes de tout le corpus.
- 2026-12-14, `BFJ-LH` ne rend que sa variable, accord de Lou. Sa
  sortie recopiait chaque colonne passée à `extract` : son unique étape
  portait `keep: all`, qui rend le tableau d'entrée complet. Le réglage
  vient du R, où EXstat ne garde la date d'une étape `time_step: none`
  que si `keep` est donné (`keepDate`, `EXstat/R/process_extraction.R`,
  vers la ligne 1929). stase la garde toujours. Mesuré sur S001 : sans
  le réglage, mêmes lignes, mêmes valeurs, mêmes lacunes, et la sortie se
  réduit à `id`, `date`, `BFJ-LH`. Seule fiche du corpus à recopier des
  colonnes qu'elle ne déclare pas (empreintes comparées aux variables
  déclarées). `tests/fingerprints.py` ne voit bouger que ses colonnes,
  re-figées. Lou se demandait si stase devait garder par défaut les
  colonnes inutilisées quand le pas de temps ne change pas : non, le
  résultat d'une fiche porte ce qu'elle déclare, et `keep="all"` reste
  à qui le demande. La figure dit "aucune agrégation temporelle" au lieu
  de "une valeur par jour" : `decoupe()` (`src/card/render.py`) ne
  consulte la nature de la fonction que sous `keep: all`, puisque quatre
  étapes sans ce réglage (`CR`, `CRS_season`, `fRl`, `fRs`, P3)
  transforment une valeur déjà unique.
- 2026-12-14, la marche à suivre jusqu'à la fusion, fixée avec Lou :
  Claude enchaîne seul tout ce qui est décidé, et Lou ne voit les
  questions qu'en une passe, en B8. Les étapes techniques des adresses
  passent sur la branche (B6 bis) au lieu d'attendre la fusion : la
  relecture de B8 couvre aussi leur promesse, et la demande à w3id peut
  partir le jour de la fusion. Les noms des fonctions de B7, proposés par
  Claude, sont validés par Lou, et écrits à l'étape B7.
