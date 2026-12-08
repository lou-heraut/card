> **Statut : en cours, ouvert le 2026-12-08.** Les étapes qui appliquent
> la nomenclature décidée dans `dev/plans/2026-12-06_nomenclature.md`
> ("Ce qui est décidé"), dans l'ordre, avec ce qui garde chaque étape.
> **État au soir du 2026-12-08** : phase A faite et poussée sur `main`
> (CI vert), B1 et B2 faites sur la branche `nomenclature`, poussée.
> **Reprendre par B5, puis B3** (ce que B3 a relevé dit pourquoi cet
> ordre), après avoir présenté à Lou ce que "Doutes" attend encore de
> lui : sa réponse sur le compte qui rend une lacune et sur la variante
> de `LF`, réexpliqués le soir même, le nom de `BFM` sur les propositions
> écrites, et les trois lignes de la table au cas par cas. Le compte et
> `BFM` changent B1 et la table : les régler avant B3. Les décisions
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
  devient un déficit (`ROADMAP.md`, "Deux libellés").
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
- [ ] **B3. Le renommage, par un script**, à valeurs identiques à travers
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
  - **ce qui cite les noms** : `src/card/alignments.yaml` (les notations
    SCHAPI et Sandre se rangent sous les nouveaux noms), les tests qui
    nomment une fiche ou une variable, le README, `docs/`, la légende du
    catalogue (`scripts/generate_catalog.py`), puis catalogue et
    thésaurus régénérés
  - `BFM-Wal` garde le nom de la table tant que Lou n'a pas tranché
    ("Doutes")
- [ ] **B4. Les calculs que les nouveaux noms imposent** :
  `mean-Q10J_yearday`, `median-Q10J_yearday`, `mean-QM_month` en douze
  membres.
- [ ] **B5. Le retrait des regroupements** et les douze fiches créées.
  Le linter refuse qu'une variable sorte de deux fiches.
- [ ] **B6. Le registre lu par le paquet.** `inputs.yaml` s'y fond,
  l'analyseur passe dans `src/card/`, le linter lit chaque nom.
- [ ] **B7. Ce que l'audit du 2026-12-08 demande avec le renommage** :
  `snowmelt_*` et `runoff_coefficient` renommées, les `method` et
  libellés qui taisent une part du calcul.
- [ ] **B8. La relecture de Lou en une passe** : sens des jetons,
  notations d'affichage françaises, libellés réécrits.
- [ ] **B9. La livraison** : `dev/renaming.md` reçoit la table,
  `CHANGELOG.md`, la version, les messages à card-api, à card4r et au
  lab, puis la fusion dans `main` quand ils sont prêts.

### Après

Le partage des étapes communes, les adresses stables
(`dev/plans/2026-12-06_stable-identifiers.md`), les versions du KGE :
`ROADMAP.md`.

## Doutes à remonter à Lou

Rempli au fil du travail. Un doute levé en chemin sort d'ici et va dans
le journal, avec ce qui l'a levé. Réponses de Lou le 2026-12-08 au soir,
chacune notée sous son point.

- **`BFM`, l'indice, se lit aussi comme le débit de base mensuel.** Avec
  sa méthode, `BFM-Wal` est à la fois la magnitude du débit de base
  (l'écart relatif entre le maximum et le minimum de son régime
  journalier, `BFM` de `src/card/functions/baseflow.py`) et `BF` suivi du
  pas `M` et de la variante `-Wal`. L'analyseur lit l'indice d'abord, si
  bien que le débit de base mensuel n'a plus d'écriture. D'ici là,
  `tests/test_nomenclature.py` tient la collision comme exception connue
  (`KNOWN_OVERLAPS`).
  **Lou : renommer, sur des propositions à trancher avec la prochaine
  session.** Ce qui fonde le choix, cherché le 2026-12-08 :
  - le nom "baseflow magnitude" désigne deux calculs selon les sources :
    l'écart brut entre maximum et minimum du régime annuel, en mm, dans
    la boîte à outils TOSSH (`BaseflowMagnitude`,
    https://tosshtoolbox.github.io/TOSSH/p2_signatures.html), et l'écart
    relatif, sans unité, dans le paquet R hsa d'Ivan Horner
    (`baseflow_regime_magnitude`, sur un régime lissé sur n jours,
    https://rdrr.io/github/IvanHeriver/hsa-R-package/man/baseflow_regime_magnitude.html),
    d'où vient celui de card. Aucun article ne l'introduit, à vérifier
    encore dans Tallaksen et van Lanen (2004), que cite la fiche
  - ce que calcule card : `(max − min) / max` du régime moyen journalier
    du débit de base, `mean-BFJ-Wal_yearday`, sans lissage. Une réduction
    sur un éclatement, que la grammaire ne sait pas écrire (comme le
    `QME` d'Oberlin) : ce reste un indice
  - les propositions, un nom d'indice que la grammaire ne lit pas, la
    lettre qui suit `BF` n'étant pas un pas de temps :
    - `BFamp-Wal`, l'amplitude relative du régime, ce que dit le calcul.
      Recommandé : le mot dit la chose, et il ne reprend pas
      "magnitude", qui chez TOSSH est un écart brut
    - `BFmag-Wal`, plus proche du nom d'aujourd'hui et de hsa, mais qui
      laisse croire au calcul de TOSSH
    - garder `BFM-Wal` et laisser le débit de base mensuel sans écriture,
      déconseillé : la règle 5 est ce qui permet de lire tout nom sans
      ambiguïté
  - dans tous les cas, `BFM` devient sa notation d'affichage, et la
    description dit l'écart avec TOSSH, sources à l'appui
    (`dev/decisions.md`, "La description guide le choix")
- **Un compte rend une lacune au lieu de 0** quand rien ne passe le
  seuil, mesuré en A7. `apply_threshold` avec `what: length` rend NaN
  quand aucun jour ne remplit la condition (`src/card/functions/threshold.py`,
  et `test_apply_threshold_no_event_is_nan` le fige), là où
  `exceedance_frequency` rend bien 0. Sur la station S001, `dtRA50mm`
  rend une lacune pour 122 années sur 132, `dtRMA20mm_month` pour 921
  mois, et `n-QJXA-10_H` pour l'horizon H1. Une moyenne, une médiane ou
  une tendance de ces séries ne voient que les années qui ont un
  événement. Treize fiches sont touchées (les `dtR*mm*`, `dtCDD*`,
  `dtCWD*`, `n-`), sans doute comme dans le paquet R. Recommandé : un
  compte vaut 0 quand la case a des données et qu'aucun jour ne passe le
  seuil, une date reste une lacune. Changement de calcul, arbitré par
  Lou (R6), qui trouverait sa place en B1.
  **Lou n'a pas vu le souci : réexpliqué le 2026-12-08 au soir, par un
  exemple (une année complète sans jour de 50 mm compte 0 jour, et card
  la rend comme une année sans données). En attente de sa réponse.**
- **Trois lignes de la table que Lou n'a pas tranchées**, conséquences
  de "aucune méthode par défaut" (2026-12-07). **Lou : au cas par cas.**
  - `BFM-Wal` : le point `BFM` ci-dessus
  - `QrJ-Wal` (aujourd'hui `dQ`), le débit rapide, débit moins débit de
    base de Wallingford, intermédiaire de `dtFlood` seulement.
    Recommandé : garder la variante, la règle même qui donne `BFJ-Wal`,
    que Lou a tranchée ; elle dit quel débit de base a été retranché
  - `dtFlood-Wal` : `Flood` est un objet du registre, qui porte toute sa
    définition. Deux voies : la méthode du débit rapide en variante
    (`dtFlood-Wal`, une crue sur le débit rapide de Lyne et Hollick
    serait `dtFlood-LH`), ou dans la définition de l'objet (`dtFlood`, et
    une autre définition demanderait un autre objet). Recommandé : la
    variante, comme pour le débit de base ; confiance moyenne
- **Quatre règles de Claude** (relecture A6). **Lou, le 2026-12-08** :
  - la période de retour vaut au moins 2 ans : **confirmé**
  - la variante de `LF` est le minimum annuel d'un débit journalier ou
    d'une moyenne glissante, `QMNA` refusé : **pas compris, réexpliqué
    le soir même, en attente**
  - la durée minimale ne s'écrit qu'avec `_ge` : **accepté** ("pourquoi
    pas"), après avoir demandé où elle sert : dans les indices du climat
    à venir, aucune fiche ne l'employant aujourd'hui
  - le zéro s'écrit avec l'unité de seuil de la grandeur : **accepté**,
    si cela suit mieux les pratiques et éclaircit
- **Pousser `main`** : Lou laisse Claude en décider. Poussé le
  2026-12-08 (phase A, aucun changement de résultat), après avoir aligné
  la tolérance des empreintes sur celle des résultats de référence, que
  le CI éprouve déjà.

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
