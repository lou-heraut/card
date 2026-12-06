> **Statut : état des lieux daté, figé.** Étape 1 de
> `dev/plans/2026-12-06_nomenclature.md` : chaque nom du corpus lu dans
> la grammaire de `dev/nomenclature.md`, avec ses collisions et ses
> exceptions. Rien n'est renommé ici. Ce que ces constats appellent est
> proposé dans le plan, qui est le seul endroit à suivre.

# Les noms de card, lus dans leur grammaire (2026-12-06)

## Comment c'est mesuré

`scripts/nomenclature/inventory.py` a lu les 226 fiches par
`card.loader.load_card` et en a tiré,
par `card.method.columns_and_entries`, chaque colonne produite avec sa
fonction, ses arguments, son pas de temps et sa fenêtre. Chaque nom a
ensuite reçu une signature, son calcul remonté jusqu'aux entrées, pour
trouver les noms qui désignent deux calculs et les calculs qui portent
deux noms. La fenêtre annuelle (`09-01` ou adaptative) est écartée de la
signature, puisqu'elle se remplace à l'exécution
(`card.extract(sampling_period=...)`) ; les fenêtres partielles
(`_summer`) y restent, elles font partie de la définition. Les rôles
`_obs` et `_sim` sont ramenés à leur grandeur. Relancé, le script donne
l'état du jour ; ce fichier garde celui du 2026-12-06.

Le corpus compte 505 noms distincts :

```
entrées et paramètres                 19
sorties seulement                    328
sorties ailleurs, intermédiaires ici 116
intermédiaires seulement              42
```

Les noms éclatés comptent un par membre (`QMA_jan` … `QMA_dec`).

## Un nom, deux choses

- **`QJ`** est la fiche du régime journalier moyen (moyenne par jour de
  l'année, `time_step: yearday`), créée le 2026-07-23. Dans la
  grammaire, chez Oberlin (tableau 1, `dev/references/oberlin-1994.md`)
  et chez le SCHAPI, `QJ` est la série des débits journaliers, celle que
  contient `QJXA`. L'entrée qui porte cette série s'appelle `Q`.
- **`QM`** est la fiche du régime mensuel (moyenne de tous les jours de
  chaque mois calendaire, `time_step: month`). Chez Oberlin, `QM` est le
  débit mensuel, la série dont `QMNA` prend le minimum. Dans le corpus,
  cette série s'appelle `QMA` (intermédiaire de `QMNA`, `rp-QMNA`,
  `delta-QMNA_H`) et `QMA_jan` … `QMA_dec` une fois éclatée.
- **`BFA`**, dans `BFM` (P2), est la moyenne du débit de base par jour de
  l'année, donc un régime. La grammaire le lit "débit de base annuel".
- **`lowLim`** a deux calculs : le quantile de `Q` sur la chronique dans
  `fQ01A`, `fQ05A`, `fQ10A`, et la moitié du maximum annuel du débit
  rapide dans `dtFlood` (`ratio_longest_run(dQXA, 2)`).
- **`upLim`** a trois calculs, le maximum sur la chronique de `VCN10`, de
  `VCN10_summer` ou de `VCN10_winter`, selon la fiche.
- **`Qlim`** se calcule par la moyenne annuelle de `Q_lim` dans
  `rp-VCN10` et `rp-VCN30`, par la moyenne annuelle de sa moyenne
  mensuelle dans `rp-QMNA`. La valeur est la même, `Q_lim` étant une
  colonne constante.
- **Le préfixe `dt`** compte les jours qui remplissent une condition
  dans `dtRA20mm` (`select: all`), et mesure la plus longue suite de
  tels jours dans `dtCDDA`, `dtCWDA` et `dtLF` (`select: longest`).
- **Le préfixe `center`** donne la date du minimum dans l'épisode de
  basses eaux (`centerLF`, `what: nanargmin`), et la date où la moitié
  du cumul annuel du débit de base est atteinte (`centerBF`,
  `snowmelt_timing`, `fraction: 0.5`).
- **`BF`** est une grandeur dans `BF-LH` et `BF-Wal` (le débit de base
  journalier), et la saison des écoulements lents dans `startBF`,
  `centerBF`, `endBF`, `dtBF`.
- **La lettre `A` finale** a deux sens. Après une statistique, elle dit
  la saison d'Oberlin (`QMNA`, minimum de l'année). Après une série, elle
  dit "une valeur par an" (`QMA_month`, `QSA_season`, `TSA_season`,
  `RMA_month`), là où Oberlin écrirait `QM` et `QS`.
- **L'absence de `A`** a trois sens : une série infra-annuelle chez
  Oberlin (`QJ`, `QM`), une valeur sur toute la chronique dans le corpus
  (`Q10`, `Q50`, `Q90`), un régime dans le corpus (`QJ`, `QM`, `QJD`).
  La règle "Régime = pas de `A` = sortie `curve`" de
  `dev/nomenclature.md` §4 est déjà démentie par `Q10`, scalaire sans
  `A`.

## Un calcul, deux noms

- `Q10` (fiche) et `lowLim` (dans `fQ10A`) sont le même calcul,
  `exceedance_quantile(Q, p=0.1)` sur la chronique.
- La médiane des débits journaliers de l'année a deux écritures dans la
  norme : `QDA` (§4, exemple, aucune fiche) et `Q50A` (fiche).
- Le régime mensuel `QM` (moyenne des jours de chaque mois, toutes
  années confondues) et la moyenne inter-annuelle de `QMA_jan` …
  `QMA_dec` ne diffèrent que par le poids des mois incomplets.
  `mean-RMA_month` et `mean-TMA_month` font le second calcul pour la
  pluie et la température ; aucune fiche ne le fait pour le débit.
- `QJC10` lisse sur dix jours le régime journalier moyen. La moyenne et
  la moyenne glissante étant linéaires, le résultat ne diffère du régime
  moyen de `VC10` qu'aux bords et par les lacunes. Pour la médiane
  (`QJDC10`), les deux ordres donnent des valeurs différentes.
- `RA`, `RA_obs` et `RA_sim` sont le même calcul sur deux rôles, ce que
  `dev/decisions.md` prévoit ("Une seule famille de variables").

## Ce qui s'écarte de la norme écrite

- **`QNA`**, et ses déclinaisons, n'a pas de pas de temps. Oberlin le
  rend obligatoire ("seules les deux premières caractéristiques, de
  grandeur et de pdt, sont toujours présentes"), et le SCHAPI écrit
  `QJ-N`. `QJXA`, son pendant, l'a.
- **`Q01A` … `Q99A`, `Q10`, `Q50`, `Q90`** mettent en position 3 un
  pourcentage de DÉPASSEMENT (`exceedance_quantile`, `Q10A` est un débit
  de hautes eaux). Le tableau du §4 définit `Pq` avec le minimum en `P0`
  et le maximum en `P100`, donc par la probabilité de NON-dépassement, et
  le SCHAPI aussi (`QJ0,1` pour `Q90`, `src/card/alignments.yaml`). La
  norme et le corpus s'opposent.
- **`RCXA1`, `RCXA5`** mêlent la grammaire et les indices ETCCDI
  (`Rx1day`, `Rx5day`), alors que le §8 dit de garder ces sigles tels
  quels. `RCXA1` est un `nanmax` des pluies journalières, ce que la
  grammaire écrit `RJXA`. Même mélange pour `dtCDDA` et `dtRA20mm`.
- **`RAl`, `RAs`, `RMAl_month`** placent l'indice de la grandeur après le
  pas de temps. Oberlin l'attache à la grandeur (`PL`, `PB`, `ETP`).
- **Les fenêtres glissantes** s'écrivent de trois façons : `VC10` (série
  intermédiaire), `RC5` (somme glissante), `QJC10` (régime lissé).
  `VCN10` sous-entend la saison `A`, `RCXA5` l'écrit.
- **L'ordre des suffixes** du §6 place `_H` avant `_month`. Le corpus fait
  l'inverse (`delta-QMA_month_H`), et `_H` n'appartient qu'aux
  identifiants de fiche : la colonne s'appelle `delta-QMA_jan`, et le
  thésaurus publie `variable/delta-QA` pour la fiche `delta-QA_H`.

## Les intermédiaires

- `VC3`, `VC10`, `VC30` (moyennes glissantes) et `RC5` (somme glissante)
  sont des séries journalières que la grammaire ne nomme pas.
- `QMA` est la série que la grammaire appelle `QM`, et `QSA` celle
  qu'elle appelle `QS`.
- `RA-mean` et `RSA-mean` sont des moyennes de pluie, intermédiaires
  seulement. Elles ne nourrissent que `elasticity` (insensible à
  l'échelle) et `RAT`, qui teste une corrélation de Spearman
  (`src/card/functions/performance.py`).
- `ET0A`, dans `RAT_ET0`, est une moyenne annuelle d'ETP, quand `ETPA`,
  `ETPMA_month` et `ETPSA_season` l'agrègent par somme.
- `dQ` et `dQXA` portent le débit rapide, que la description de
  `dtFlood` appelle `Qr`.
- `QA` vaut, dans `epsilon_R` et `epsilon_T`, la moyenne annuelle sur une
  année adaptative, quand la fiche `QA` prend l'année du 1er septembre.
  C'est une différence de procédure, que l'exécution peut de toute façon
  remplacer.
- `upLim`, `lowLim`, `Qlim`, `QlimM` sont des noms locaux. Les deux
  premiers sont pourtant des variables que la grammaire sait nommer : le
  maximum de `VCN10` sur la chronique, le quantile de `Q` sur la
  chronique.

## Les fenêtres saisonnières

`_summer` va du 1er mai au 30 novembre et `_winter` du 1er novembre au
30 avril : les deux couvrent novembre, et "summer" dure sept mois. Les
dates ne vivent que dans le `sampling_period` des fiches, aucun registre
ne définit ces jetons.

## Ce qui vérifie un nom aujourd'hui

Presque rien. Le linter (`src/card/schema.py`) exige que l'`id` soit le
nom du fichier, et que deux fiches qui publient la même variable en
disent la même chose (`_check_libelles_partages`). Il tient aussi la
classification, les unités, `relative` et le `method`. Aucune règle ne
lit un nom pour le confronter au calcul ou à la classification, et rien
ne compare les calculs de deux colonnes homonymes : `lowLim` et `upLim`
ont chacun plusieurs calculs sans qu'aucun test ne rougisse. Les jetons
vivent en prose (`dev/nomenclature.md`) et, pour les entrées, dans
`src/card/inputs.yaml`.
