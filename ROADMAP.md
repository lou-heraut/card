> **Statut : ce qui reste à faire, et seulement cela,** pour le corpus de
> fiches : le moteur a sa feuille de route dans stase, le service dans
> card-api. Ce qui est fait en sort et devient une entrée de
> `CHANGELOG.md`, qui renvoie au document expliquant le détail. Un point
> devenu trop lourd ouvre un plan daté dans `dev/plans/`, vers lequel ce
> fichier renvoie tant qu'il est en cours. Les sections portent des titres
> et non des numéros : un numéro ne se cite pas durablement.

# Feuille de route de card (mise à jour 2026-12-08)

## Une nomenclature qui tienne (en cours depuis le 2026-12-06)

Les noms se règlent avant les adresses, tant qu'en changer ne coûte rien.
`QJ` désigne à la fois la série journalière et le régime moyen, et la
question revient sans cesse. Une seule famille de variables, des séries
de base nommées par la grammaire, des règles écrites pour durer :
`dev/plans/2026-12-06_nomenclature.md`, où Lou a tranché tous les points
le 2026-12-08. La recherche qui fonde les règles, pratiques françaises
comprises, est dans `dev/plans/2026-12-07_grammar-review.md`.
L'application est suivie dans
`dev/plans/2026-12-08_nomenclature-application.md` : la cohérence des
décisions et les gardes sur `main`, puis l'application sur une branche
tant que card-api n'est pas prêt. Les fiches qui regroupent des
variables (`allLF`, `RA_all`…) se retirent avec le renommage (Lou,
2026-12-08).

## Des adresses stables pour le thésaurus (attend la nomenclature)

C'est ce qui bloque les modules `get-data-*` du lab. Ils publieront des
observations dont la grandeur est nommée par un concept de card, et ne
peuvent pas citer une adresse qui changera
(`dev/messages/2026-12-06_card-api-lab.md`). Les décisions sont prises,
et la mise en œuvre est suivie dans
`dev/plans/2026-12-06_stable-identifiers.md`.

## Ne rien calculer deux fois (après le renommage)

Une étape importante pour Lou, celle qui l'inquiète le plus
(2026-12-08). Le mécanisme touche card, stase et le thésaurus, et
changera beaucoup de choses : relecture, tests et implémentation à sa
mesure, dans un plan daté de `dev/plans/` ouvert le jour où il commence.
Deux parts, un même principe, ne pas recalculer ce qui est déjà connu.

**Les étapes communes d'un même appel.** Une fiche décrit toute sa
procédure (`dev/decisions.md`), si bien que 91 fiches sur 226 recopient
à l'identique la chaîne d'une autre avant leur dernière étape (55
`delta-`, 15 `median-`, 8 `mean-`…, mesuré le 2026-12-08). Les fiches qui
regroupent des variables, comme `allLF`, n'existaient que pour calculer
une fois des étapes communes, et elles disparaissent avec le renommage
(`dev/plans/2026-12-06_nomenclature.md`, point 12). Mesuré le 2026-12-08
sur les données de test, avec un prototype jetable : `allLF` prend
1,4 s, ses cinq fiches 4,1 s, et 1,7 s quand l'extraction calcule une
seule fois les étapes identiques des fiches demandées ensemble, aux
valeurs identiques. card-api demande toutes les fiches d'une requête en
un seul appel (`src/card_api/pipeline.py`), il en profitera. Lou a
choisi le 2026-12-08 de ne pas attendre ce partage pour retirer les
regroupements : un appel qui demande les cinq fiches de l'étiage est
plus lent d'ici là.

**Repartir d'une variable intermédiaire.** Demandé par Lou le
2026-12-06 : calculer `QMNA-5` depuis une table de `QMNA` déjà calculés,
sans repasser par le débit journalier. card connaît déjà la chaîne de
colonnes qu'une fiche déclare (`src/card/method.py`). Une piste :
commencer au premier process dont toutes les entrées sont présentes dans
les données. Elle suppose que les colonnes intermédiaires portent le nom
de la variable qu'elles sont, ce que la nomenclature établit. La sortie
doit dire de quelle variable fournie le calcul est parti. C'est
l'objectif qui justifie de ranger toutes les variables de card, entrées
comprises, dans une seule famille (Lou, 2026-12-07).

Ce que le plan devra trancher, relevé le 2026-12-08 :

- ce qui reconnaît une étape déjà calculée : les étapes elles-mêmes,
  comparées à l'identique, ou le nom de la variable, qui ne dit pas la
  procédure (début de l'année, seuils de lacunes)
- où vit le mécanisme : card, qui connaît les fiches, ou stase, qui
  exécute les étapes
- l'accord avec ce que l'appel règle déjà : suffixes, colonnes de
  paramètre, `rename=`, `sampling_period=`
- la mémoire : ne garder que les étapes qu'une autre fiche de l'appel
  reprendra
- la preuve : les mêmes valeurs avec et sans partage, sur tout le corpus

Composer les fiches, où `delta-QMNA_H` prendrait `QMNA` en entrée, est
écarté (`dev/decisions.md`).

## Les trois versions du KGE, chacune dans sa fiche (2026-12-08)

Demandé par Lou. Les trois versions sont vérifiées sur leurs sources
(`dev/plans/2026-12-06_nomenclature.md`, "Ce qui est décidé", le KGE) :
Gupta et al. (2009), Kling et al. (2012), Tang et al. (2021). card
calcule les deux premières (`KGE(method=…)`,
`src/card/functions/performance.py`), et seule la première a une fiche.

- ajouter le calcul de 2021 à `KGE`, avec ses références et un test
- quatre fiches : `KGE-Kling`, `KGE-Tang`, `KGEsqrt-Kling`,
  `KGEsqrt-Tang`, `KGE` et `KGEsqrt` devenant `KGE-Gupta` et
  `KGEsqrt-Gupta` avec le renommage
- leurs descriptions guident le choix (`dev/decisions.md`, "La
  description guide le choix") : ce que Kling et al. reprochent au α de
  2009, les pièges relevés par Santos et al. (2018), la valeur que le KGE
  donne au débit moyen (Knoben et al., 2019), sources lues avant
  d'écrire, textes relus par Lou en une passe

Après la relecture de la nomenclature.

## Le seuil de lacunes, à repenser (2026-12-07)

Soulevé par Lou en choisissant `mean-QM_month`, le régime mensuel
calculé en deux étapes. Un fait pour commencer : sur un pas mensuel, le
`max_na_pct: 3` des fiches n'admet aucun jour manquant. Un jour sur 31
fait 3,2 %, et stase écarte une case dont la part de lacunes dépasse le
seuil (`_napct > NApct_lim`, `src/stase/extraction.py`). Un mois auquel
manque un seul jour est donc écarté, dans `QMNA` comme dans `QM_month`.
Un second fait, relevé le 2026-12-08 : un cumul (`RA`, `ETPA`, par
`nansum_strict`, `src/card/functions/aggregation.py`) additionne les
jours présents, si bien qu'une année admise à 3 % de lacunes perd jusqu'à
3 % de son cumul sans que rien ne le signale. Une moyenne par jour n'a
pas ce biais. Un troisième fait, du même jour : `max_na_years` n'est pas
placé partout au même endroit. Sur les étapes qui le portent, 66 sont
sans agrégation (le lissage, la séparation du débit de base) et 160
agrègent. stase coupe la partie la plus courte d'une chronique autour
d'une lacune d'au moins ce nombre d'années, à l'étape qui porte le
réglage (`_apply_nayear_lim`, `src/stase/extraction.py`) : avant le
lissage dans `median-tVCN10` et `VCN10_summer`, après dans `tVCN10`.
Même résultat sur les données de test, qui n'ont pas de lacune de dix
ans. L'effet sur une vraie lacune n'est pas mesuré.

C'est une passe à part, d'uniformisation et de consolidation du procédé
scientifique, où d'autres incohérences restent sans doute à trouver,
rien de cela n'étant encore testé (Lou, 2026-12-08). Rien n'est décidé,
et ce n'est pas urgent.

## Le début d'année appliqué manque aux métadonnées (2026-12-08)

Soulevé par Lou pendant la nomenclature. Le début de l'année
hydrologique est de la procédure et reste hors du nom
(`dev/plans/2026-12-06_nomenclature.md`, "Ce qu'un nom doit tenir"),
donc la sortie doit le porter. Aujourd'hui, les métadonnées recopient la
`sampling_period` déclarée par la fiche, et non celle passée à
`extract(sampling_period=...)` : `_meta_frame` ne la reçoit pas
(`src/card/extraction.py`). Une sortie calculée en début fixe
(`"preferred"`, protocole MAKAHO) se décrit donc comme adaptative. La
même question vaudra pour toute procédure hors du nom.

## Deux libellés qui ne disent pas le calcul (2026-12-07)

Relevés pendant la prise de recul sur la grammaire
(`dev/plans/2026-12-07_grammar-review.md`, "Constats en chemin").
Indépendants de la nomenclature.

- `vLF` et ses déclinaisons s'appellent "volume de déficit", et leur
  description parle d'une somme d'écarts au seuil. La fonction
  `deficit_volume` additionne le débit écoulé pendant l'épisode, comme
  le paquet R, et le `method` le dit. **Décidé par Lou le 2026-12-07 :
  le calcul change**, le nom et la description sont justes. Le déficit
  est la somme de ce qui manque sous le seuil, la caractéristique d'un
  étiage selon l'OMM (WMO-No. 1029, section 8). Douze fiches emploient la
  fonction : version majeure, résultats de référence re-figés, rupture de
  parité avec R consignée dans `dev/r-origin.md`, version publiée le jour
  même. Confirmé le 2026-12-08 après vérification : le volume écoulé
  pendant l'épisode n'est un indice publié nulle part (recherche en
  anglais et en français), il ne devient donc pas une fiche à part. Le
  nom suit la nomenclature, `vdxLF-Q10JNA`.
- `startBF`, `centerBF`, `dtBF`, `delta-startBF` et `delta-centerBF`
  portent le libellé anglais de leurs voisines de `LF` ("Start of low
  flows"…). Le français les distingue, "écoulements lents" et "basses
  eaux". Corriger l'anglais, et voir si le linter doit refuser deux
  variables qui partagent un libellé.

## Les dates du débit de base devant une lacune (2026-12-08)

Un défaut de calcul, mesuré : un seul jour manquant dans l'année déplace
les dates de `startBF`, `centerBF`, `endBF` et `dtBF` de plusieurs mois,
le cumul du débit de base s'arrêtant à la première lacune. Douze fiches,
le paquet R fait de même. La mesure, la cause et la correction (une
ligne) sont dans `dev/audits/2026-12-08_names-and-computations.md`.
Version majeure des douze fiches, parité R rompue et consignée, version
publiée le jour même. À faire avec le renommage de ces fiches
(`tBFA-Wal_10p` …), ou avant si Lou le préfère.

## Un compte vaut zéro, pas une lacune (2026-12-08)

Mesuré en figeant les empreintes du corpus : quand aucun jour ne remplit
la condition, `apply_threshold` rend une lacune au lieu de 0 pour une
durée (`what: length`, `src/card/functions/threshold.py`). Sur la
station S001 des données de test, `dtRA50mm` rend une lacune pour 122
années sur 132, `dtRMA20mm_month` pour 921 mois. Une moyenne, une
médiane ou une tendance de ces séries ne voient que les années qui ont un
événement. Treize fiches sont touchées, sans doute comme dans le paquet
R. La proposition et la mesure :
`dev/plans/2026-12-08_nomenclature-application.md`, "Doutes". Un
changement de calcul, donc une décision de Lou.

## Ce que l'état des lieux du 2026-12-08 demande en plus

`dev/audits/2026-12-08_names-and-computations.md` confronte chaque sortie
à son calcul. Hors du défaut ci-dessus, il relève deux choses à faire
avec le renommage, les fiches étant réécrites de toute façon :

- trois fonctions dont le nom ne dit pas le calcul, `snowmelt_*` et
  `runoff_coefficient`, à renommer avec une trace dans
  `dev/renaming.md`
- des `method` et des libellés qui taisent une part du calcul (`dtFlood`,
  l'opérateur de l'épisode `LF`, le dénominateur de `fQ01A`) ou
  s'écartent de leurs voisins.

## Les copies de chaîne, gardées par un test (2026-12-08)

Une fiche décrit toute sa procédure (`dev/decisions.md`), si bien que 91
fiches recopient la chaîne d'une autre, et une copie peut s'en écarter
sans que rien ne le signale. Un test comparera chaque fiche à préfixe
(`delta-`, `median-`, `mean-`, `alpha-`, `n-`, `rp-`) à sa fiche de
base, étape par étape, avec ses exceptions écrites et leur raison : les
`rp-` font passer la colonne de seuil, les niveaux de retour et `BFI` se
recalculent par période dans les `delta-`. La comparaison faite le
2026-12-08 trouve un écart sans raison : `tVCN10_summer` porte un
`is_date` d'étape, que le moteur ignore et que le linter laisse passer.
Elle trouve aussi `median-tVCN10`, qui place son `max_na_years` ailleurs
que `tVCN10`. Cela relève du seuil de lacunes (plus haut), où les deux
habitudes du corpus se trancheront.

À faire avant d'appliquer le renommage, qui réécrira les fiches et leurs
copies.

## La séparation du débit de base, par année ou sur la chronique (2026-12-08)

Relevé en vérifiant `vBF` contre sa source. L'OMM recommande de séparer
le débit de base sur toute la chronique, puis de sommer par année, "to
avoid the loss of some days at the start and end of each year"
(WMO-No. 1029, 2008, section 5.2). `BFI-Wal` le fait. `vBF` et les dates
du débit de base (`startBF` …) séparent année par année, en prolongeant
le débit de base en ligne droite aux deux bords de chaque année
(`approx_extrap`, `src/card/functions/baseflow.py`). L'effet ne touche
que les premiers et derniers jours de l'année, et n'est pas mesuré : les
données de test sont synthétiques. À mesurer sur des chroniques réelles,
puis à décider. Le calcul et la source de `vBF` sont justes par
ailleurs (`dev/plans/2026-12-06_nomenclature.md`, "Ce qui est décidé").

## Relier les données aux fiches par grandeur (après les adresses)

Demandé par le lab le 2026-12-06. card accepterait des observations en
format long (entité, grandeur, procédure, date, valeur) et relierait
chaque grandeur à l'entrée d'une fiche, sans deviner. Aujourd'hui la
liaison se fait par nom de colonne, ou d'office quand une seule colonne
numérique répond à une seule entrée (`_check_input_vars`,
`src/card/extraction.py`), et c'est pourquoi card-api n'accepte que les
fiches dont l'entrée est `Q`.

- Une variable qui ne répond qu'à une place de la fiche s'y relie
  d'elle-même.
- Deux places qui prennent la même variable (aujourd'hui `Q_obs` et
  `Q_sim`) se remplissent selon ce que dit la demande.
- Une liaison ambiguë s'arrête, avec un message qui dit quoi préciser.

card remet en colonnes pour stase tant que stase ne lit pas le format
long. Dépend de la nomenclature et des adresses : une fiche dit quelles
variables elle prend, et les données citent ces variables.

## Deux alignements CF à revoir (relevés par le lab le 2026-12-06)

CF demande qu'une variable soit dans une unité physiquement équivalente à
l'unité canonique de son nom standard (conventions CF 1.12, section 3.3).

- `R` est aligné sur `precipitation_amount`, en kg m-2, et compte en mm.
  Le nom en lame d'eau est `lwe_thickness_of_precipitation_amount`, en m.
- `ETP` est aligné sur `water_potential_evaporation_amount`. La table 95
  a aussi `water_potential_evapotranspiration_amount`, dont la
  définition est celle de l'ETP. Tous deux sont en kg m-2.

Changer l'alignement, ou écrire pourquoi le nom actuel est préféré.

## `RAT_ET0` parle d'évapotranspiration de référence (2026-12-06)

Sa description et sa méthode disent "reference evapotranspiration", et la
série qu'on y a mise est l'ETP (Lou). Depuis le 2026-12-06, son entrée
`ET0_obs` attend la grandeur ETP (`dev/decisions.md`). Reste une question
scientifique, qui ne bloque rien : ce que la fiche doit dire.

## Rendre le thésaurus autoportant (plan arrêté le 2026-08-14)

Le vocabulaire nomme tout et ne définit presque rien, et 1 082 de ses
triplets dépendent de sept concepts étrangers qui ne portent aucun
libellé chez nous. **Le plan est arrêté, l'implémentation reste à
faire** : quatre lots, ce qui ne doit pas changer, et les trois gardes
qui empêcheront que ça se défasse.

Tout est dans `dev/plans/2026-08-14_self-sufficiency.md`, et rien n'en est recopié ici.

## Nom PyPI de card (PEP 541)

Le nom `card` sur PyPI est occupé par une réservation VIDE : mesuré le
2026-08-05, la release unique de 2019 ne contient aucun module Python et
`pip install card` n'installe rien. C'est le motif le plus solide de
PEP 541, celui du projet invalide.

**En attente des administrateurs de PyPI** : les trois étapes sont
faites, il n'y a plus qu'à attendre leur réponse. Les preuves, les textes,
les dates d'envoi et le lien de la demande vivent dans `dev/plans/2026-08-06_pypi-name.md`,
qui est le seul endroit qui les porte.

Ne rien publier sur PyPI tant que la demande n'est pas tranchée :
`card-stase` reste le nom de repli du `pyproject.toml`, et l'import est
`card` dans tous les cas.

## Le kwarg `relative` de `delta` est déductible (2026-08-13)

Mesuré pendant le chantier `relative` : le kwarg `relative` passé à la
fonction `delta` dans un `process` et le champ `meta.global.relative`
expriment **la même propriété**, l'un du côté du calcul, l'autre du côté
de la déclaration. Ils s'accordaient déjà 77 fois sur 82 avant
correction, et les 5 écarts se sont tous révélés être des erreurs.

Le kwarg pourrait donc être déduit du `relative` de la variable de BASE
que le `delta` consomme, au lieu d'être écrit une seconde fois. Même
raisonnement que le retrait d'`operator` : une valeur écrite deux fois
finit par diverger, et la fiche seule ne peut pas dire laquelle a raison.

Ce qu'il faudrait regarder avant : le `delta` de `card.functions` est une
fonction publique dont `relative` est un paramètre légitime ; le déduire
côté fiche ne doit pas retirer à quelqu'un qui appelle la fonction
directement la possibilité de le choisir. La piste porte donc sur le
LOADER (remplir le kwarg depuis la déclaration quand la fiche ne l'écrit
pas), pas sur la signature.

Rien ne presse : depuis la correction, le linter tient déjà les deux
d'accord par l'unité.

## Signalement amont des fiches R cassées

Des fiches plantent dans le paquet R lui-même, donc sans référence
croisée possible. Le signalement en amont est devenu actionnable le
2026-07-22, la cause étant diagnostiquée : **lesquelles, et pourquoi, se
lisent dans `dev/r-origin.md`** (deux familles, dont l'une est un
`summarise` que dplyr a durci sous des fiches qui fonctionnaient).

Ce qui reste à faire, et qui n'est écrit qu'ici :

- correctif probable côté EXstat pour la première famille : basculer
  l'appel de `summarise` vers `reframe` quand la fonction rend un
  vecteur ; la seconde famille est à creuser séparément, sa cause n'est
  pas établie ;
- le diagnostic vaut pour la version de R installée ici : le rejouer sur
  l'environnement de l'utilisateur avant d'ouvrir le signalement.

## Référence R gelée : deux pistes optionnelles

La référence croisée est dans le dépôt depuis le 2026-08-05
(`dev/r-origin.md`). Deux choses restent possibles, aucune nécessaire.

- **La porter de 206 à 217 fiches.** Onze fiches ne tournent plus dans le
  paquet R avec dplyr >= 1.1, donc la référence gelée ne les couvre pas.
  Les récupérer demande un R d'époque, image rocker ou snapshot Posit
  daté. Ne redeviendra jamais plus facile qu'aujourd'hui, et se périme un
  peu plus chaque année.
- **Câbler `run_py_corpus.py` en CI.** Devenu possible maintenant que la
  référence est versionnée, mais demande de refabriquer les 18 Mo
  d'entrée à chaque exécution. Bonus, pas un manque : la garde de
  non-régression est `test_py_golden.py`, et elle tourne déjà.

## Références externes : la bibliographie, et les notations officielles

Deux choses distinctes, longtemps confondues ici, et elles n'ont pas le
même lieu.

**La bibliographie** ancre une fiche standardisée sur son article :
identifiants climdex/ETCCDI (RCXA1 ↔ RX1day, RCXA5 ↔ RX5day,
dtCDDA ↔ CDD, dtCWDA ↔ CWD...). **Les citations s'écrivent dans le
style de HAL** (Lou, 2026-12-08) : "Pierre Nicolle, Vazken Andréassian,
… et al.. Technical note: RAT … Hydrology and Earth System Sciences,
2021, 25 (9), pp.5013-5027.", tel que l'API de HAL le donne
(`citationFull_s`). Le champ `source` d'une fiche devient une liste de
références, chacune avec sa citation et son DOI, pour que le renvoi soit
net. Mesuré le 2026-12-08 : 35 fiches citent 9 textes, dans des styles
qui ne s'accordent pas (capitales, guillemets français, DOI tantôt là,
tantôt non), et Sankarasubramanian et al. y sont datés de 1991 dans 4
fiches, pour 2001 (Water Resources Research 37, comme le dit la
docstring d'`elasticity`). Chantier à part, après la relecture de la
nomenclature : le format, le linter, le catalogue, l'export SKOS.

**La notation officielle du SCHAPI est alignée depuis le 2026-08-14**,
pour quinze variables et une grandeur d'entrée. Comment c'est fait, ce
qui est écarté et pourquoi, et les deux correspondances laissées de côté
faute d'une décision de leur part : `dev/plans/2026-08-14_thesaurus.md`, sections « La
notation officielle française » et « Ce qui reste ouvert ». Rien n'est
recopié ici.

Une règle qui vaut pour toute extension, en revanche, parce qu'elle est
propre à ce chantier : **rien ne se dérive**, la table s'écrit à la
main. Décoder un nom de variable serait le piège d'`operator` en pire,
les deux grammaires descendant du même Oberlin 1992 et se ressemblant
assez pour qu'une correspondance fausse passe inaperçue.

## Lint temps réel sous Emacs

Objectif : valider les YAML pendant l'édition. Deux voies :
- générer un **JSON Schema** des fiches (depuis schema.py) et brancher
  `yaml-language-server` (paquet Emacs `lsp-mode` ou `eglot`), la voie
  standard, autocomplétion incluse ;
- ou un checker flycheck maison qui appelle
  `python -m card.schema <fichier>` (déjà supporté en CLI, plus simple
  mais sans autocomplétion).

## Deux réserves laissées dans des descriptions (2026-08-03)

Le chantier des descriptions est livré (cf. `CHANGELOG.md`). Deux points
n'ont pas pu être tranchés faute d'information :

- `CR` et `CRS_season` s'appellent « coefficient correctif » sans que la
  fiche ni le code ne disent comment appliquer la correction. Leur
  description s'arrête donc au fait, le rapport simulé sur observé.
- Celle d'`a-FDC` lit la pente comme une mesure de variabilité du régime,
  ce qui est la lecture usuelle mais reste une lecture.

## Deux fonctions circulaires sans usage

`circular_ratio` et `circular_difference` ne sont employées par aucune
fiche (mesuré le 2026-08-03). Ce sont des portages de R, donc la question
est une question de PARITÉ, pas de ménage : les retirer romprait la
correspondance avec `CARD`/`EXstat`, les garder laisse deux fonctions
qu'aucun test de fiche n'exerce. À trancher avec le sort du portage.

Leur voisine `difference_longest_run`, elle, a été retirée le 2026-08-03 :
créée par symétrie le 2026-07-31, aucune fiche ne l'a jamais employée
(cf. `dev/renaming.md`).

## `meta.sampling_period` : prose d'un côté, littéral Python de l'autre

Une partie du corpus écrit une phrase (« Mois du maximum des débits
mensuels »), une autre un littéral brut (`['01-09', '31-08']`) que la
figure doit reformater pour le rendre lisible. Même famille de problème
que `method` avant sa refonte : un champ qui porte deux formes sans règle.
Repéré pendant le chantier `method`, pas traité.

## Une donnée de FONCTION complète les métadonnées affichées d'une fiche (2026-08-12)

Gêne exprimée par l'utilisateur, non tranchée. Elle est réelle et voici
sa mesure exacte.

La figure d'une fiche tire toutes ses **phrases** du `method` de la
fiche : plus aucune docstring de fonction n'y entre, c'était l'objet du
chantier `method`. Mais elle dessine aussi un **grain**, les lignes
marquées `◦` (« Une valeur par jour », « Une seule valeur, répétée sur
toute la chronique »), et celui-là se calcule depuis `time_step` et
`keep` du process.

Dans un cas, ces deux champs ne suffisent pas : `time_step: none` avec
`keep: all`, qui recouvre deux comportements opposés. `render.decoupe`
consulte alors `is_transform`, attribut posé **sur la fonction Python**
dans `card/functions/`. C'est le seul endroit du paquet qui le lise.

Mesuré le 2026-08-12 : **124 process sur 504, dans 91 fiches**. Deux
exemples, dont les YAML sont identiques à cet endroit :

```
VCN10 P1        time_step: none, keep: all, rollmean_center
                → « Une valeur par jour »
n-VCN10-5_H P3  time_step: none, keep: all, return_level
                → « Une seule valeur, répétée sur toute la chronique »
```

**Pourquoi il existe** : la version précédente devinait, en cherchant le
préfixe `nan` et deux noms écrits en dur dont `quantile`. Le renommage
`compute_Qp` → `exceedance_quantile` a laissé la chaîne derrière lui et
six figures ont annoncé « une valeur par jour » pour un seuil unique.
`is_transform` est la déclaration minimale qui a remplacé cette
devinette.

**Pourquoi ça gêne quand même** : une fiche doit être autoportante, et
là une ligne de sa figure dépend de code hors de la fiche.

Les trois sorties possibles, aucune satisfaisante en l'état :

- **la fiche le déclare** : il faudrait le redire à chaque process, pour
  une propriété inhérente à la fonction et identique partout où elle est
  appelée. C'est de la duplication, et elle peut se contredire ;
- **la figure renonce à la ligne** : on perd une information que le
  lecteur utilise, et qui est juste ;
- **une troisième voie reste à trouver**, par exemple faire porter la
  nature de la sortie par le `func` de la fiche plutôt que par la
  fonction, ou la déduire de la chaîne de colonnes déclarée.

**Ce qui est déjà tranché** : c'est une propriété d'**affichage**, pas de
sens. Elle ne peut donc pas fonder un alignement sémantique, et
`dev/plans/2026-08-11_site-skos.md` l'écarte explicitement de l'export SKOS.

## Raffiner `method` par étape, en plus de la classification (2026-08-12)

La facette `statistic` classe la variable par son opération TERMINALE,
une valeur par variable produite. Elle répond au besoin de familles et à
`hasStatisticalModifier` d'I-ADOPT, qui est facultatif et peut être
unique.

Elle ne dit rien de la **chaîne** : `VCN10` est un minimum d'une moyenne
mobile de dix jours, et seule la première moitié est classée. Le besoin
est réel mais **différent** : la chaîne ne permettrait pas la
classification globale d'une variable, et la classification ne permet pas
de décrire la chaîne. Aucune des deux ne remplace l'autre.

Si on la veut un jour, sa place est identifiée : `method` est indexé par
process et par colonne produite, soit **856 entrées** dans le corpus, et
c'est exactement la granularité où une opération vaut un mot. Deux formes
possibles :

- un bloc parallèle indexé comme `method`, que le linter vérifierait de
  la même façon qu'il vérifie déjà la correspondance des clés ;
- ou l'entrée de `method` qui devient une table,
  `{statistic: mean, text: "..."}`, plus juste mais imposant une
  migration de format sur les 856 entrées, alors que `method` vient
  d'être refondu (`dev/plans/2026-08-03_method-field.md`).

Le vocabulaire, lui, serait le même : celui de la facette `statistic`.
Donc rien de ce travail n'est perdu si on s'y met plus tard.

**Devenu un prérequis le 2026-08-13, et pas seulement un confort.** Le
thésaurus sait maintenant dire qu'une statistique porte sa fenêtre
(« minimum sur l'année hydrologique »), et le vocabulaire CPM sait
chaîner une mesure statistique à une autre, ce qui écrirait « minimum
annuel d'une moyenne sur 10 jours » d'un seul tenant. Ce qui manque pour
le faire est exactement cette piste : la statistique de l'étape
INTERMÉDIAIRE. La deviner voudrait dire lire un nom de fonction, c'est
le piège d'`operator`. Détail et forme visée : `dev/plans/2026-08-11_site-skos.md`,
section « Deux choses arrêtées en chemin ».

## Revue de code du package (lisibilité, dé-boîte-noire)

Crainte utilisateur : code trop compliqué ou alambiqué par endroits.
À son initiative, mais aides possibles : un `ARCHITECTURE.md` qui
explique le pipeline en langage simple (loader, stase, compactage), et
une passe de simplification ciblée sur `extraction.py`, qui concentre la
complexité (kwargs-colonnes, colonnes creuses, fan-out).

## Documentation utilisateur étendue

- README : section « développer sa fiche » faite (copy_cards puis
  extract(path=...) puis `python -m card.schema`) ; à étoffer d'un
  exemple complet de fiche commentée ligne à ligne ?
- Pages : tutoriel pas-à-pas avec données réelles.

## Export SKOS et site de documentation

Le besoin s'est concrétisé le 2026-08-11 : ces deux pistes sont sorties du
registre et ont leur propre plan. **Les deux sont livrées en 0.12.0**, et
il en reste deux publications, chacune dans son document :

- `dev/plans/2026-08-11_site-skos.md` : ce qui a été construit, l'audit des vocabulaires
  qui reste la référence du modèle, et les trois bascules du jour où le
  site part en ligne ;
- `dev/plans/2026-08-14_thesaurus.md` : la mesure de leur thésaurus et
  la forme du nôtre. La question "à côté de Theia/OZCAR ou dedans" est
  tranchée depuis le 2026-12-06, à côté et avec nos propres adresses
  (`dev/decisions.md`).

Ne rien noter ici de ce qui les regarde. La piste d'un `GET /v1/concepts`
côté service vit dans les décisions de card-api.

## Exposer les codes d'unité UCUM

Chaque unité des fiches a son code UCUM depuis le chantier SKOS, dans
`src/card/alignments.yaml`, section `units`, que le linter tient et que
`card.ttl` publie. Un client ne le voit pourtant nulle part ailleurs : ni
`card.info`, ni le registre des entrées, ni card-api ne l'exposent. Et la
surface `S` (`km^{2}`) n'est pas dans la table, aucune fiche ne
l'employant encore. Le lab en a besoin pour vérifier qu'un module publie
une grandeur dans l'unité de son concept
(`dev/messages/2026-12-06_card-api-lab.md`). Ce qui reste : lire le code
dans cette table partout où une unité s'affiche, sans le recopier.

## Tendance des régimes mensuels et saisonniers (limite structurelle)

`card.trend` ne s'applique qu'aux fiches `output: series` (une valeur par
année). `QM` (régime mensuel, `curve`) et `QSA_season` (agrégat saisonnier)
ne sont donc pas tendançables, alors qu'une tendance du régime mensuel
aurait du sens. Ce n'est pas un bug : ces fiches collapsent ou indexent le
temps autrement que par année, ce que le modèle série-annuelle de stase ne
couvre pas. Piste future : une variante `output: series` par mois/saison
(le fan-out `_month`/`_season` existe déjà côté valeurs), ou un mode trend
qui accepte un axe sous-annuel. Noté à la revue card-api du 2026-07-24, à
ne pas traiter maintenant.

## Ce que HydroPortail calcule et que card n'a pas (inventaire 2026-08-14)

Relevé en alignant card sur la notation officielle du SCHAPI, en lisant
leurs quatre documents, leur aide en ligne, la nomenclature Sandre 513 et
la fiche de statistiques d'une station réelle. C'est un inventaire de
CORPUS : chaque ligne est une fiche possible, aucune n'est décidée.
L'intérêt du repère est que le SCHAPI fixe en partie la pratique
française, donc une absence ici est une absence que des utilisateurs
verront. Ce qui a été relevé dans LEUR documentation est ailleurs :
`dev/schapi-feedback.md`.

**Sept absences qui ont un sens hydrologique clair.**

- **QCNn** (`QiXnJ-N` chez eux, code Sandre `QCN`) : le plus petit
  maximum de n débits consécutifs, seuil au-dessous duquel les débits
  sont restés n jours. Seuil d'étiage, et c'est une procédure HYDRO 2
  historique.
- **QCXn** (`QiNnJ-X`, Sandre `QCX`) : le symétrique en crue, le plus
  grand minimum de n débits consécutifs.
- **QME**, débit moyen d'étiage (Sandre) : le débit du mois dont la
  moyenne inter-annuelle est la plus faible. card a la courbe `QM`, donc
  les douze valeurs, mais ne publie pas son minimum.
- **DCE**, débit caractéristique d'étiage : le débit journalier non
  atteint 10 jours par an. Notion réglementaire, très citée.
- **DCC**, débit caractéristique de crue : dépassé 10 jours par an.
- **DCn**, débit caractéristique de durée n mois (1, 3, 6, 9) : égalé ou
  dépassé pendant n mois de l'année.
- **Durées cumulées ou maximales sous ou sur un seuil**, avec ajustement
  et période de retour (`dc()`, `dx()`), qu'ils annoncent comme leur
  nouveauté en hautes eaux. card a des durées, mais attachées à des
  définitions hydrologiques fixes, jamais à un seuil libre. Même famille
  que la piste « durées cumulées de dépassement » plus bas.

Les trois premières sont des variables au sens de card. Les trois
suivantes sont la même idée à une paramétrisation près : `DCE` et `DCC`
sont des quantiles sur chronique entière, comme `Q10`, `Q50` et `Q90`,
mais exprimés en jours par an. Les créer serait moins un ajout qu'une
extension de la famille `Q<p>` vers leurs valeurs usuelles.

**Deux différences de déclinaison, pas des absences.**

- Leur fiche de station porte `Q3J-N (VCN3)` pour **chacun des douze
  mois**. card décline `VCN3` par saison (`_summer`, `_winter`), pas par
  mois. Les deux se défendent ; le fan-out mensuel existe déjà côté
  valeurs.
- `DCNn` et `DCXn` sont des débits journaliers de **rang** n dans
  l'année. card a `Q90A`, `Q95A`, `Q99A`, la même idée par fréquence.

**Hors périmètre assumé, à ne pas compter comme un manque.** Toute la
famille instantanée (`QIX`, `QIN`, `QIXJ`, `QINJ`, et le `Q-X (CRUCAL)`
instantané) : card part de chroniques journalières. Les hauteurs, pour la
même raison. Et les ajustements de lois de distribution, qui sont leur
métier : card produit l'échantillon, `stase` fait les niveaux de retour
là où une fiche le demande.

**Ce que card a et qu'ils n'ont pas**, pour que le tableau soit
équilibré : débit de base et séparation d'hydrogramme, dates et volumes
d'étiage, durées de crue, précipitations, températures,
évapotranspiration, tendances, performance de modèle et sensibilité
climatique. Le recouvrement est étroit, et il est entier du côté des
basses et hautes eaux de débit.

## Fiches futures

- **Rc** (vrai coefficient de ruissellement adimensionnel) :
  86,4 × ΣQ/ΣR / S, avec la surface S en colonne constante d'entrée
  (déjà au registre inputs.yaml) ;
- **le nombre d'étiages par an** (`nLF-Q10JNA`) et **la durée des
  remontées entre deux étiages**, idées de Lou du 2026-12-08. La première
  demande d'ajouter le nombre d'épisodes à `apply_threshold`
- **indices climatiques de température** : gel, jours d'été, nuits
  tropicales, vagues de chaleur et de froid demandent `Tx` et `Tn` en
  entrée, que card n'a pas. Les degrés-jours et la saison de croissance
  se calculent sur la température moyenne. Ce que les sources mesurent,
  et comment la grammaire l'écrit :
  `dev/plans/2026-12-07_grammar-review.md`, "Les épisodes du climat"
- **durées cumulées de dépassement** (jours/an, famille DC d'Oberlin,
  préfixe dt) si le besoin se confirme ;
- fiches personnelles de l'utilisateur (en local via copy_cards puis
  contribution).

### Complétion de symétrie restante (inventaire 2026-07-18)

Trous relevés lors de l'inventaire familles x déclinaisons, non créés
pour l'instant (décision : se limiter au lot climatologique
mean-QSA_season, mean-TMA_month, mean-RMA_month, ETPSA_season,
ETPMA_month et aux cases isolées median-centerLF, median-tVCX3,
median-tVCX10, faits le 2026-07-18). Les dix `delta-` saisonniers des
caractéristiques d'étiage en sortent le 2026-12-08 : ils seront créés au
retrait de `delta-allLF_summer_H` et `delta-allLF_winter_H`
(`dev/plans/2026-12-06_nomenclature.md`, point 12). À reprendre si le
besoin se confirme :

- **compagnons de niveaux de retour** (4 fiches) : delta-VCN30-2_H et
  delta-QMNA-5_H (modèle delta-VCN10-5_H), n-VCN30-2_H et n-QMNA-5_H
  (modèle n-VCN10-5_H) ;
- **maxima saisonniers de précipitations** : RCXSA1_season,
  RCXSA5_season (modèle RSA_season + RCXA1/RCXA5) ;
- **coefficient d'écoulement mensuel** : CRM_month (modèle CRS_season) ;
- **miroirs basses eaux des fréquences fQ** : fQ90A, fQ95A, fQ99A
  (temps passé sous le quantile) + deltas ; opérateur inversé par
  rapport à fQ01A, pas une pure déclinaison ;
- absences uniformes assumées, à rediscuter seulement si un usage les
  demande : aucun median- saisonnier, aucune variante saisonnière côté
  hautes eaux (VCX*_summer...), ratios annuels uniquement, famille
  alpha- limitée au trio MAKAHO (QA, QJXA, VCN10).

## Palettes : questions ouvertes (2026-07-18)

État : les fiches à grandeur non ambiguë sont toutes équipées (héritage
de la fiche mère ; voir dev/renaming.md 2026-07-18 pour l'orientation ETP).
Quatre palettes sémantiques en usage : marron vers vert (quantités
d'eau), bleu vers rouge (température), violet vers orange (dates et
durées de crue), vert vers marron (durées et volumes d'étiage, ETP :
assèchement).

- **Scores de performance et indices sans unité** (KGE, NSE et
  variantes, Bias, STD_ratio, epsilon_R/T, RAT_*, QR_ratio, RA_ratio,
  BFI-LH/Wal et leurs deltas, BFM, a-FDC) : laissés sans palette
  volontairement. Si on les équipe un jour, il faudra une palette
  divergente centrée sur la valeur de référence (1 pour KGE/NSE, 0 pour
  les deltas de BFI), décision non prise.
- **dtFlood** : partage la palette violet vers orange avec les dates, et
  non la palette d'assèchement de dtLF/dtBF. Examiné le 2026-07-18 et
  conservé : une durée de crue représente un risque (dégâts), pas un
  assèchement, et une crue plus longue n'est pas « plus d'eau » ; la
  dynamique diffère de celle des étiages. Si on veut un jour distinguer
  le risque de crue des dates par une palette dédiée, c'est une
  décision à part.
