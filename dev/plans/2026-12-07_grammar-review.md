> **Statut : en cours, ouvert le 2026-12-07. Le 2026-12-08, DRIAS et
> ClimPACT sont lus, les points ouverts ont une proposition, et Lou en a
> tranché la plupart le même jour (plan de nomenclature, "Ce qui est
> décidé"). Reste le registre (point 11 des propositions).** Une prise de recul sur la
> grammaire proposée dans `dev/plans/2026-12-06_nomenclature.md` : ce que
> font les normes et la recherche, françaises comprises, sur ce qui
> compte, fractionne ou mesure une durée, et sur la longueur des noms. La
> recherche est faite, une proposition est écrite, et une partie en est
> tranchée le 2026-12-07 avec Lou. Les décisions vivent dans "Ce qui est
> décidé" du plan de nomenclature, ce fichier porte la recherche, ses
> sources et ce qui reste ouvert. **Reprendre par "Ce qui reste à faire",
> en fin de fichier, un sujet à la fois.** Les sections de la proposition
> datent d'avant les décisions : en cas d'écart, le plan de nomenclature
> fait foi. Il reste en place une fois terminé, avec son état ici.

# Prendre du recul sur la grammaire

## Pourquoi

Le 2026-12-07, la revue type par type a avancé tant qu'un type suivait
une règle déjà admise : le mois, les saisons, les régimes, les fenêtres.
Elle a achoppé sur les parts. `f` ou `_ratio` a été tranché, puis rouvert
dans l'heure : le mot d'une notion ne se choisit pas seul quand il touche
toute une zone de la grammaire, ici compter des jours, prendre une
fraction, mesurer une durée. Lou a demandé de s'arrêter, de chercher ce
qui se fait ailleurs, et de revenir avec une proposition cohérente et
justifiée.

Lou doute aussi de noms comme `dtTnJ_lt0C` pour le `FD` de l'ETCCDI, le
nombre de jours de gel : juste et systématique, mais lourd. La question
est de ne pas faire un tank. Jusqu'où un nom peut-il s'allonger en
restant lisible ? Quand un code établi doit-il rester le nom, et non
devenir une notation ?

## La carte des notions (étape 3, à revoir avec Lou)

Dix notions, toutes séparées par au moins une source, chacune avec ce
qui la nomme ailleurs et ce que card en a. Les sources sont détaillées en
fin de fichier.

1. **Le nombre de jours où une condition tient.** CF
   `number_of_days_with_X_below_threshold`. ETCCDI `FD`, `SU`, `R20mm`.
   DRIAS `TNFD`, `TX30D`, `RR1MM` ("Nb j où…"). SCHAPI `dC(QJ<10)`, "la
   durée cumulée annuelle". Oberlin, la famille `DC` des durées cumulées.
   OMM `SumD`. GETARI `frostdaystmin`. card : `dtRA20mm`, `dtRA01mm`.
2. **La part du temps où elle tient.** CF
   `fraction_of_time_with_X_above_threshold`, unité 1. ETCCDI `TX90p`
   ("percentage of days"). Probablement DRIAS `RRq99refD`, sans unité
   et sans définition dans son tableau. xclim
   `wetdays_prop`, unité 1. GETARI `raifreq`, en %. Le glossaire Eau et
   biodiversité appelle "fréquence" exactement ce rapport. card : `fQ01A`.
3. **La longueur du plus long épisode**, des jours consécutifs. CF
   `spell_length_of_days_with_…`. ETCCDI `CDD`, `CWD`. DRIAS `PXCDD`
   ("max du nb j consécutifs"). SCHAPI `dX(QJ<10)`, "la durée maximale
   annuelle". OMM `MaxD`. xclim `*_max_length`. card : `dtCDDA`,
   `dtCWDA`, `dtLF`.
4. **Le nombre d'épisodes.** xclim `*_spell_frequency` ("number of …
   periods"). ClimPACT `HWN`. GETARI `numbheatwav`. Olden et Poff `FL1`,
   "low flood pulse count". card : rien.
5. **La longueur moyenne des épisodes.** CAMELS `high_q_dur`. TOSSH
   `high_Q_duration`. Olden et Poff `DL16`. xclim
   `freezethaw_spell_mean_length`. card : rien.
6. **Les jours pris dans des épisodes d'une longueur minimale.** ETCCDI
   `WSDI` (au moins 6 jours). DRIAS `TXHWD` (plus de 5 jours). xclim
   `*_total_length`. ClimPACT `HWF`. card : rien.
7. **Le cumul de la grandeur sur les jours retenus.** ETCCDI `R95p`,
   `PRCPTOT`. GETARI `heatsumtmean`. card : `vLF` (par son calcul, voir
   "Constats en chemin"), `vBF`.
8. **L'écart cumulé au seuil.** Le déficit de l'OMM et de Tallaksen et
   Van Lanen. Les degrés-jours de DRIAS (`HDD`, et `CDD` pour la
   climatisation). card : rien, alors que `vLF` en porte le nom.
9. **La part d'une grandeur dans son tout.** CF `X_fraction`. ISO 80000-1
   "mass fraction". DRIAS `PFL90`, "Fraction des précip quot intenses".
   GETARI `hrainpart`. CAMELS `frac_snow`. Berghuijs et al. (2014), f_s.
   Le `BFI`, que l'OMM définit comme une "proportion of total flow".
   card : `RAl_ratio`, `RAs_ratio`, `Rl_ratio`, `Rs_ratio`, `BFI`.
10. **Le rapport de deux grandeurs différentes.** CF `ratio_of_X_to_Y`,
    d'unité [X]/[Y]. CAMELS `runoff_ratio`, `aridity`. card :
    `QR_ratio`, `STD_ratio`, `CR`.

Deux notions voisines ne sont pas dans cette zone et gardent leur place :
la probabilité (Oberlin `F`, le `Freq[…]` du SCHAPI, les quantiles et les
périodes de retour de card) et les dates (`t`, `start`, `end`).

## La pratique française

- **DRIAS** (Météo-France), tableau des indicateurs atmosphériques du
  2023-12-01. Les codes ne suivent pas une grammaire : la pluie s'écrit
  `P` (`PAV`, `PQ90`, `PXCDD`) ou `RR` (`RR`, `RR1MM`, `RRR99`), le
  nombre de jours se marque par `D` (`TX30D`) ou ne se marque pas
  (`TX35`, `TR`). Les définitions disent toujours "Nb j où", avec
  l'opérateur : `<` pour le gel et les jours secs, `>` pour les journées
  estivales et les nuits tropicales, `>=` pour la pluie et les fortes
  chaleurs. `Q` y désigne un quantile au sens du non-dépassement
  (`TXQ90`, "q90 des Tx quot"). "Fraction" y est la part d'un cumul
  (`PFL90`, en %), "fréquence" une part d'années (`TPSPI`) et le nom de
  `RRq99refD`, que le tableau ne définit pas. Les jours de forte chaleur sont définis par `TXi >
  35°C` sur la page de définitions et par `Tx quot >= 35°C` dans le
  tableau.
- **SCHAPI**, HydroPortail. La grammaire de l'aide en ligne (`QmJ`,
  `Qm3J`, `QmM-N`) est déjà relevée dans `src/card/alignments.yaml`. La
  liste des analyses statistiques ajoute ce qui touche cette zone :
  `dX(QJ<10)(100)`, "la durée maximale annuelle pendant laquelle le débit
  moyen journalier est inférieur à 10 m3/s, de période de retour 100
  ans", et `dC(QJ<10)(100)`, la même en "durée cumulée". La condition s'y
  écrit avec son opérateur, la période de retour après elle. `QX3J-N`
  (l'ancien `QCN3`) est le minimum annuel des débits "dépassés
  continuement sur 3 jours".
- **Sandre**, dictionnaire du référentiel hydrométrique 2.4 : un
  mnémonique de seuil est libre ("Aucune règle d'écriture n'est
  imposée"), avec pour exemples `VCN3 2`, `QMNa`, `QIX 10`, `QJX 20`.
- **Glossaire Eau et biodiversité** (OFB), entrée "Fréquence" : le
  rapport entre le nombre d'observations où `Q ≤ a` (étiage) ou `Q ≥ b`
  (crue) et le nombre total d'observations. C'est une part du temps, et
  c'est le calcul de `fQ01A`.
- **GETARI** (INRAE AgroClim, version 2.0.1). Des codes en minuscules,
  sans seuil : le seuil est un paramètre ou s'écrit dans la définition,
  toujours strict. `freq` y est une part de jours en %, `numb` un nombre
  de vagues, `part` une part de la pluie (`hrainpart`), `froststart` et
  `frostend` le premier et le dernier jour de gel.
- **Oberlin (1994)**, `dev/references/oberlin-1994.md` : `VC` (volume sur
  une durée continue), `QC` (seuil tenu continûment), `DC` (durées
  cumulées, "donc non continue a priori"). La distinction entre durée
  continue et durée cumulée est déjà là.

## Ce que disent les mots

- **"Fréquence" a cinq sens** dans les sources lues : un nombre de jours
  par an (CAMELS `high_q_freq`), une part de jours (TOSSH, glossaire Eau
  et biodiversité, GETARI, card), un nombre d'épisodes (xclim
  `*_spell_frequency`, Olden et Poff `FL3`), un nombre de jours pris dans
  des épisodes (ClimPACT `HWF`), une probabilité (Oberlin, SCHAPI, et
  l'OMM : "a proportion of years"). Le mot ne peut définir aucun jeton.
- **"Fraction" et "proportion"** désignent toujours la part d'un tout,
  que ce tout soit le temps ou une grandeur : CF (`fraction_of_time`,
  `X_fraction`), l'ISO 80000-1 ("mass fraction"), le CDC ("the numerator
  is included in the denominator"), et l'OMM, qui emploie le même mot
  pour la courbe des débits classés ("Proportion of time a given flow is
  exceeded") et pour le `BFI` ("Proportion of total flow").
- **"Ratio"** désigne le rapport de deux grandeurs distinctes : CF
  (`ratio_of_X_to_Y`), le CDC ("The numerator and denominator need not
  be related"). Selon l'ISO 80000-1, lue à travers Glavič (2021),
  "ratio" vaut pour deux grandeurs de même dimension, "coefficient" pour
  deux dimensions différentes.
- **"Pourcentage"** ne doit pas entrer dans le nom d'une grandeur, selon
  l'ISO 80000-1 (même source) : c'est une manière d'exprimer une
  fraction.
- **La pratique est plus lâche** : xclim nomme `liquid_precip_ratio` ce
  qu'il décrit comme "Fraction of liquid to total precipitation", TOSSH
  appelle le `BFI` un "ratio", ClimPACT nomme `HWF` (heatwave frequency)
  un nombre de jours.

## Les codes d'une source à l'autre

Les codes établis se contredisent, d'une source à l'autre et parfois
dans une même source :

- `CDD` est la plus longue suite de jours secs pour l'ETCCDI, et le
  cumul des degrés-jours de climatisation pour DRIAS
- `wetdays` et `drydays` comptent des jours de pluie ou sans pluie dans
  xclim, des jours d'humidité relative au-dessus de 60 % ou au-dessous de
  40 % dans GETARI
- DRIAS donne deux opérateurs pour ses jours de forte chaleur (voir plus
  haut)
- une même notion a un code par source : le nombre de jours de gel est
  `FD` (ETCCDI), `TNFD` (DRIAS), `frostdaystmin` (GETARI), `frost_days`
  (xclim)
- `TX90p` est, pour l'ETCCDI, le pourcentage de jours au-dessus du centile
  90 de `TX`. Pour DRIAS, la valeur de ce centile est `TXQ90`, et pour
  ClimPACT `TX95t` (le `t` marque une valeur de seuil)

Un code n'a donc de sens que dans sa source. card fait déjà ce constat
pour le SCHAPI et le Sandre, dont les codes sont des notations rangées
par registre (`src/card/alignments.yaml`).

## La proposition (étape 4, à valider par Lou)

### Le principe

Toute variable de la zone se calcule en trois temps, dans les sources
lues comme dans card :

1. une série journalière et une condition sur elle, qui marque des jours
2. au besoin, leur regroupement en épisodes, des jours consécutifs, et le
   choix d'un épisode
3. une mesure : un nombre de jours, une part, un volume, une date

La fonction `apply_threshold` de card a exactement ces paramètres
(`src/card/functions/threshold.py`). Le nom les écrit, un jeton pour
chacun, pris dans une liste fermée :

```
apply_threshold   X      lim     where   what     select
nom               cœur   seuil   _op     mesure   choix

dtRJ_ge20mm       RJ     20mm    ge      dt       (tous les jours)
dtXRJ_lt1mm       RJ     1mm     lt      dt       X (le plus long)
```

Un linter peut donc confronter le nom à l'appel que fait la fiche, ce
que demande la règle 3 de "Ce qu'une machine vérifie" dans le plan de
nomenclature. Les fiches du corpus suivent déjà cette correspondance :
`select: all` pour `dtRA20mm`, `select: longest` pour `dtCDDA`.

### Les jetons

La mesure, soudée, donne une valeur par an et son unité :

- `dt`, un nombre de jours. Sans choix, tous les jours où la condition
  tient : les durées cumulées d'Oberlin et du SCHAPI. Avec `X`, la
  longueur du plus long épisode : la durée maximale du SCHAPI. Pour `dt`,
  le plus long épisode est aussi le maximum, comme `X` dans `QJXA`.
- `f`, une part, sans unité, toujours d'un tout. Du temps quand une
  condition ou un quantile suit (`fQ01A`, inchangé). De la grandeur mère
  quand une grandeur partielle suit (`fRsA`, la part solide des
  précipitations de l'année).
- `v`, le volume entre la série et le seuil sur les jours retenus : le
  déficit sous un seuil, l'excès au-dessus. C'est le "volume" d'un
  épisode dans l'analyse par seuil de l'OMM. Il demande une condition ou
  un épisode. Révisé le 2026-12-07 avec la correction de `vLF`, qui en
  porte le nom.
- `start` et `end`, le premier et le dernier jour retenu. Avec `X`, le
  début et la fin du plus long épisode.
- `t` (la date d'une statistique) et `center` (réservé aux épisodes du
  registre) ne changent pas.

Le choix :

- rien, pour tous les jours où la condition tient
- `X`, pour le plus long épisode (`select: longest`)

La condition garde ses opérateurs, `_lt`, `_le`, `_gt`, `_ge`. Le seuil
qui les suit est l'un de ceux-ci :

- un nombre suivi de l'unité de la grandeur, que le registre donne et que
  la machine vérifie (`20mm` sur `R`, `0C` sur `Tn`, `20C` refusé sur `R`)
- un nombre négatif, précédé de `m` (`dtTnJ_ltm2C`), comme le `TNltm2` de
  ClimPACT
- `0` sans unité, pour un seuil nul (`fQJ_le0`, le `zero_q_freq` de
  CAMELS)
- `lim`, un seuil fourni en colonne, et un quantile de la même série,
  comme aujourd'hui

Une période de retour se place après la condition, comme dans le
`dX(QJ<10)(100)` du SCHAPI : `dtXQJ_ltlim-10`. L'ordre des suffixes
devient variante, condition, retour, rôle, fenêtre. Les noms sans
condition ne changent pas.

### Le cumul sur les jours retenus (ajouté le 2026-12-07, à valider)

Le cumul d'une grandeur sur les seuls jours où une condition tient
(`R95p`, `PRCPTOT` de l'ETCCDI) ne demande pas de jeton. L'agrégat du pas
de temps suit déjà la règle de la case vide : `RA` est un cumul parce que
la pluie s'accumule, `QA` une moyenne parce qu'un débit est un taux. Il
suffit de lui permettre de ne retenir que certains jours, la condition
portant toujours sur les valeurs journalières :

```
RA_gt95p       R95p (ETCCDI)     cumul annuel des pluies des jours au-dessus du centile 95
RA_ge1mm       PRCPTOT (ETCCDI)  cumul annuel des pluies des jours d'au moins 1 mm
RS_ge1mm_DJF                     le même, en hiver
QA_ltlim                         débit moyen des jours sous le seuil
```

La condition n'est permise qu'après un agrégat du pas de temps (`A`, `M`,
`S`) sans statistique : `QJ_ltlim` et `QMNA_ltlim` restent refusés. Le
prototype modifié lit ces noms.

### Les parts et les rapports

`f` écrit les parts, et `_ratio` sort de la grammaire. Ce qui décide :

- les normes réservent "fraction" à la part d'un tout et "ratio" au
  rapport de deux grandeurs distinctes (voir "Ce que disent les mots")
- l'OMM emploie un même mot pour la part du temps et la part du débit,
  ce que fait `f`
- card a deux vrais rapports, `QR_ratio` et `STD_ratio`. Avec `_ratio`
  pour les parts, le suffixe aurait deux sens
- `f` est déjà une part du temps dans `fQ01A`, et f_s est la notation de
  la part neigeuse chez Berghuijs et al. (2014)

`Rl_ratio` et `Rs_ratio` deviennent `fRl` et `fRs` (sur la chronique,
comme `Q90`), `RAl_ratio` et `RAs_ratio` deviennent `fRlA` et `fRsA`.
Aucune valeur ne change. `BFI` reste le nom, `fBF` est refusé avec un
renvoi. `QR_ratio` et `STD_ratio` restent au registre des indices.

Le risque : un lecteur peut lire `fRsA` comme une fréquence des chutes de
neige, ce que xclim appelle `snowfall_frequency`. La règle qui tranche
est courte : sans condition, `f` est la part d'une grandeur, avec une
condition la part du temps (`fRsJ_ge1mm`, la part des jours de neige).

### Ce qu'est un nom, ce qu'est une notation

Trois règles, qui répondent à la question des codes établis :

1. Le nom suit la grammaire dès qu'elle sait écrire la notion.
2. Un registre (épisodes, indices) ne nomme que ce que la grammaire ne
   sait pas écrire. C'est la règle que le plan pose déjà pour les
   indices, étendue aux épisodes. Une exception s'écrit au registre avec
   sa raison, quand le code est le nom de la notion dans toutes les
   sources de sa discipline et sans homonyme ailleurs : `BFI` (OMM,
   CAMELS, TOSSH).
3. Un code d'une autre source est une notation de cette source, jamais un
   nom (voir "Les codes d'une source à l'autre").

La règle 2 revient sur une décision du 2026-12-07 : `CDD` et `CWD`
sortent du registre des épisodes, puisque `dtX` les écrit, et `CDD` a un
homonyme chez DRIAS. `dtCDDA` devient `dtXRJ_lt1mm`, `dtCWDA`
`dtXRJ_ge1mm`, avec leurs déclinaisons par mois et par saison. `CDD`,
`CWD` (ETCCDI), `PXCDD` et `PXCWD` (DRIAS) deviennent leurs notations.
Restent au registre les épisodes que la grammaire ne sait pas écrire :
`LF`, dont le seuil vient d'une autre variable (le maximum de `VCN10`),
`Flood`, dont l'épisode est celui qui contient le maximum, et la saison
des écoulements lents `BF`, définie par des parts du volume annuel.

L'autre voie garde `dtCDD` et `dtCWD` comme exceptions écrites, comme
`BFI`. Elle est plus courte, mais `CDD` ne remplit pas le critère de
l'exception, et la grammaire devrait refuser `dtXRJ_lt1mm` au profit d'un
code que DRIAS emploie pour autre chose.

### La longueur

Mesurée sur les 444 sorties distinctes du corpus, renommées :

```
                    médiane   90 % des noms   maximum
brouillon du plan   9         15 ou moins     21 (delta-centerLF_summer)
cette proposition   11        15 ou moins     21 (delta-centerLF_summer)
```

La différence vient des 34 sorties de `CDD` et `CWD`, mois et saisons
compris, qui gagnent 6 caractères (`dtCDD_jan` devient
`dtXRJ_lt1mm_jan`). La forme borne la longueur : un préfixe, un soudé,
un choix, un cœur, une condition, puis des suffixes dans un ordre fixe.

Un nom n'est pas lu seul. Le catalogue l'affiche avec son libellé et ses
notations, si bien que `dtTnJ_lt0C` se présente avec "Nombre de jours de
gel" et `FD`. Un code court n'est lisible que pour qui le connaît. La
seule étude trouvée sur la longueur des identifiants porte sur le code
informatique : d'après son résumé, des mots y font trouver une erreur
20 % plus vite que des abréviations ou des lettres, et la longueur seule
n'explique pas la compréhension (Hofmeister et al., 2016 et 2019). C'est
un indice, pas une preuve pour des noms de variables.

### Le faux ami des centiles

Dans la grammaire décidée le 2026-12-06, `Tx90pA` est la valeur du
centile 90 de `Tx` chaque année, le `TXQ90` de DRIAS. Pour l'ETCCDI,
`TX90p` est la part des jours au-dessus de ce centile, que card écrit
`fTx90pA`. Même chaîne, autre notion.

- **Garder `p` et écrire le faux ami au registre** (recommandé), comme
  celui de `QJ` avec le SCHAPI. Aucune fiche ne publie de centile de
  température ou de pluie, et dans une condition (`_gt90p`, `fTx90pA`)
  `p` se lit comme à l'ETCCDI.
- Écrire le centile `q`, comme DRIAS (`Txq90A`). Mais `q` désigne
  couramment le débit spécifique en hydrologie, une grandeur que card
  pourrait accueillir.

### Ce qui reste réservé

Ces notions sont trouvées dans les sources, sans fiche. La proposition
leur garde une place et ne crée pas de jeton. Le prototype les refuse
aujourd'hui.

- Le nombre d'épisodes (notion 4) est une mesure soudée. `n`, qui compte
  déjà les années dans le préfixe `n-`, est le candidat naturel.
- La longueur moyenne des épisodes (notion 5) est un choix, à côté de
  `X`.
- Les jours pris dans des épisodes d'une longueur minimale (notion 6)
  demandent une seconde condition, sur la durée (`_ge6J`).
- Un seuil multiple d'une statistique (9 fois la médiane chez CAMELS)
  pourrait s'écrire `_gt9Q50`.
- La part d'un cumul pris les jours où une condition tient (`R95pTOT`,
  `PFL90` de DRIAS) n'a pas de forme. Le registre d'indices l'accueillera
  si une fiche le demande.

### Ce qui change dans le corpus, par rapport au brouillon du plan

41 sorties prennent un autre nom que dans le brouillon :

```
brouillon du plan                      cette proposition
dtCDD et ses 16 déclinaisons           dtXRJ_lt1mm, dtXRJ_lt1mm_jan …
dtCWD et ses 16 déclinaisons           dtXRJ_ge1mm, dtXRJ_ge1mm_jan …
Rl_ratio, Rs_ratio                     fRl, fRs
RlA_ratio, RsA_ratio                   fRlA, fRsA
vBF, median-vBF, delta-vBF             BFA-Wal, median-BFA-Wal… (à valider)
```

`vBF` est le volume annuel du débit de base (`snowmelt_volume`,
`src/card/functions/baseflow.py`). Le prototype le lisait comme le volume
de la saison des écoulements lents : l'homonymie de `BF` relevée par
l'audit fait là une erreur de lecture. Proposé le 2026-12-07 : `BFA`, le
débit de base moyen annuel, comme `QA`. Oberlin tient la moyenne et le
volume pour la même variate "aux unités près", et une moyenne supporte
les jours manquants qu'une somme compte comme des zéros. L'unité passe
des hm³ aux m³/s, donc la sortie change.

## Ce que l'épreuve mesure (2026-12-07)

Une copie du prototype, modifiée selon la proposition, a lu les mêmes
listes que `scripts/nomenclature/trial.py`, plus deux nouvelles. Le
prototype du dépôt n'est pas touché : il suivra la décision de Lou.

- **Le corpus**, 505 noms : tous se lisent. 61 fiches changent de sortie
  (57 avec le brouillon du plan), 57 seulement d'intermédiaires.
- **Les 116 noms hors corpus** : 112 se lisent, les 4 mêmes sont
  refusés. `tCDD` l'est désormais parce que `CDD` n'est plus un épisode.
- **38 noms tirés des sources**, tous lus. Les principaux suivent.
- **36 noms fautifs**, tous refusés, dont 15 nouveaux : une part écrite
  `_ratio`, `f` suivi de `X`, `t` avec une condition, `v` sur une
  température, un seuil dans l'unité d'une autre grandeur.
- **Les 4 notions réservées**, toutes refusées.

```
nom proposé        notations (source)
dtTnJ_lt0C         FD (ETCCDI), TNFD (DRIAS), frostdaystmin (GETARI)
dtTxJ_lt0C         ID (ETCCDI), TXFD (DRIAS)
dtTxJ_gt25C        SU (ETCCDI), SD (DRIAS)
dtTnJ_gt20C        TR (ETCCDI et DRIAS)
dtTxJ_ge30C        TXge30 (ClimPACT), TX30D (DRIAS)
dtTnJ_ltm2C        TNltm2 (ClimPACT)
dtRJ_ge1mm         RR1MM (DRIAS)
dtRJ_ge20mm        R20mm (ETCCDI), PN20MM (DRIAS)
dtXRJ_lt1mm        CDD (ETCCDI), PXCDD (DRIAS)
dtXRJ_ge1mm        CWD (ETCCDI), PXCWD (DRIAS)
fRJ_ge1mm          wetdays_prop (xclim)
fTx90pA            TX90p (ETCCDI)
dtR99pA            RRR99 (DRIAS)
RA_gt95p           R95p (ETCCDI)
RA_ge1mm           PRCPTOT (ETCCDI)
startTnJ_lt0C      froststart (GETARI)
endTnJ_lt0C        frostend (GETARI)
dtQJ_ltlim         dC(QJ<seuil) (SCHAPI), SumD (OMM)
dtXQJ_ltlim        dX(QJ<seuil) (SCHAPI), MaxD (OMM)
dtXQJ_ltlim-10     dX(QJ<seuil)(10) (SCHAPI)
fQJ_le0            zero_q_freq (CAMELS)
fRsA               frac_snow (CAMELS), f_s (Berghuijs et al.)
TnJXA              TNx (ETCCDI)
RJXA               Rx1day (ETCCDI), Rx1D (DRIAS)
R5JXA              Rx5day (ETCCDI)
```

La correspondance vaut à la procédure près, qui reste hors du nom :
l'ETCCDI prend ses centiles sur une période de base (1961-1990), ceux des
précipitations sur les seuls jours humides, et DRIAS sur sa période de
référence. Un quantile pris sur les seuls jours de pluie reste une limite
déjà notée dans le plan de nomenclature.

## Constats en chemin

- **`vLF` ne calcule pas un déficit.** Son libellé dit "Deficit volume of
  low flows" ("Volume de déficit des basses eaux"), sa description "la
  somme des écarts entre la moyenne sur 10 jours et le maximum des
  VCN10". La fonction `deficit_volume` additionne les valeurs de `VC10`
  sur le plus long épisode (`what="X"`, `src/card/functions/threshold.py`),
  comme `compute_VolDef` dans le paquet R (`../CARD-R/R/threshold.R`).
  C'est le volume écoulé pendant l'épisode. Le déficit de l'OMM est la
  somme des écarts au seuil (WMO-No. 1029, section 8.3). Le `method` des
  fiches dit le calcul réel. Douze fiches emploient la fonction. Noté
  dans `ROADMAP.md`.
- **Quatre paires de variables partagent leur libellé anglais.**
  `startBF`, `centerBF`, `dtBF` et `delta-startBF`, `delta-centerBF`
  s'appellent comme leurs voisines de `LF` ("Start of low flows",
  "Duration of low flows"…). En français, "écoulements lents" et "basses
  eaux" les distinguent : c'est la traduction anglaise qui les confond.
  Le linter compare une variable d'une fiche à l'autre, pas deux
  variables entre elles. Noté dans `ROADMAP.md`.
- **L'origine du `BFI`**, citée de mémoire dans le plan (Low Flow
  Studies, 1980), est autre : l'OMM la situe dans une étude britannique
  des étiages (Gustard, 1983 ; Gustard et al., 1992), avec des blocs de
  cinq jours et un facteur de 0,9 (WMO-No. 1029, section 5.2). Le rapport
  de 1980 y est cité pour les minima annuels. Corrigé dans le plan de
  nomenclature, point 7.
- **La notation f_s** de la part neigeuse est attestée par les auteurs
  dans leur présentation et leur résumé à l'EGU 2014. L'article de 2014
  n'a pas été lu.

## Deux niveaux de notation, une idée de Lou (2026-12-07)

Retenue comme direction le 2026-12-07. Elle répond au problème de `LF` :
un nom court ne peut pas porter à la fois la définition exacte et la
notion générale. Une première forme est décidée le même jour (plan de
nomenclature, "Ce qui est décidé") : le nom nu est la notation du groupe
(`startLF`, `BFJ`), un suffixe de variante désigne un membre
(`startLF-VCN10`, `BFJ-LH`), sans membre par défaut. Le tableau
ci-dessous est antérieur à cette décision. Revu le 2026-12-08 : le nom
ne classe pas, la classification réunit les définitions d'une notion
("Ce qui reste à faire", point 1).

```
niveau                         ce qu'il dit                 exemple
nom de la variable             le calcul, précisément       startXQJ_ltQ70
notation du groupe             la notion, en code lisible   startLF
libellé du groupe              la notion, en mots           "Début d'étiage"
notations des autres sources   le code d'une source         CDD (ETCCDI)
```

Un groupe réunit les définitions différentes d'une même notion. Le
groupe "début d'étiage" contient le début du plus long épisode sous un
seuil fixe (`startXQJ_ltQ70`), sous le maximum des `VCN10` (la
définition actuelle de `startLF`), sous le maximum des `VCN3` (que le
SCHAPI préfère), etc. Chaque membre a un nom qui dit sa définition, un
peu long s'il le faut. Le groupe a sa propre notation courte, `startLF`,
celle qu'on met dans un graphique et que tout le monde suit. Un projet
choisit son membre et peut afficher le groupe.

Ce qui reste à voir avant d'en fixer la forme :

- **Les systèmes de catégories de card**, à vérifier ensemble : les
  facettes de `src/card/topics.yaml` (dont `phenomenon`), les tableaux du
  thésaurus (`dev/plans/2026-08-14_thesaurus.md`, "Geste 1 bis"), qui
  regroupent les variables ne différant que par un paramètre et se
  calculent depuis la classification, et ce nouveau groupe, qui réunit
  des définitions différentes et doit donc se déclarer dans la fiche.
- **Le mot.** "Famille" désigne déjà les tableaux du thésaurus dans les
  documents d'août.
- **Les définitions à seuil fixe** : deviennent-elles aussi des variantes
  (`startLF-Q70`) ou gardent-elles leur forme grammaticale
  (`startXQJ_ltQ70`) ? Ouvert.

## Revue d'un échantillon de noms (2026-12-07)

Une soixantaine de noms écrits avec les règles du jour, notés par
Claude selon leur lisibilité, puis relus avec Lou.

- **`n-VCN10-5`, `delta-QJXA-10`, `rp-`** ne choquent pas Lou, sans que
  rien soit tranché. Un jeton s'apprend une fois, `f` pas plus que `rp`.
- **Le `J` de `TnJ` et `TxJ`** redit ce que `n` et `x` disent déjà (le
  minimum et le maximum du jour). La moyenne du jour s'écrit aujourd'hui
  `TJ`, où le `J` n'est pas redondant. Les autres sources écrivent `TM`
  (ClimPACT), `tg` (xclim), "Tm quot" (DRIAS), `tmean` (GETARI). Ouvert.
- **Le `A` de `fQ01A`.** `f` collé donne une valeur par an quand une
  condition suit (`fRJ_ge1mm`), mais la part sans lettre de pas de temps
  est prise sur la chronique (`fRl`, comme `Q90`). Les deux règles ne
  disent pas la même chose de l'absence de `A`, et une part du temps sur
  toute la chronique (sous un seuil fourni, par exemple) ne s'écrit pas.
  Ouvert.
- **`Flood`** est le seul épisode écrit comme un mot, avec une majuscule
  initiale. C'est un événement, la crue du maximum annuel, et non une
  période sous un seuil. Ouvert.
- **Encore ouverts** : les séparateurs à l'intérieur des noms d'indices
  (`a-FDC`, `epsilon_R`, `STD_ratio`), les capitales serrées après `X`
  (`dtXRJ`), les empilements de variante, de fenêtre et de préfixe
  (`median-centerLF-VCN10_winter`).

## Les 27 indices de l'ETCCDI dans la grammaire (2026-12-08)

Lue en entier le 2026-12-08 sur la liste de l'ETCCDI (sources). Chaque
indice reçoit son nom selon les règles décidées au 2026-12-08, ou la
raison pour laquelle la grammaire ne sait pas l'écrire. Plutôt que de
réserver des notions "pour plus tard", vérifier que la grammaire écrit
ce que la climatologie emploie déjà (Lou, 2026-12-08).

```
code      définition (ETCCDI)                                 nom card              état
FD        jours où TN < 0 °C, par an                           dtTnA_lt0C            écrit
SU        jours où TX > 25 °C                                  dtTxA_gt25C           écrit
ID        jours où TX < 0 °C                                   dtTxA_lt0C            écrit
TR        jours où TN > 20 °C                                  dtTnA_gt20C           écrit
TXx       maximum de TX, par mois                              TxJXA_month           écrit
TNx       maximum de TN, par mois                              TnJXA_month           écrit
TXn       minimum de TX, par mois                              TxJNA_month           écrit
TNn       minimum de TN, par mois                              TnJNA_month           écrit
Rx1day    maximum de RR, par mois                              RJXA_month            écrit
Rx5day    maximum des cumuls sur 5 jours, par mois             R5JXA_month           écrit, voir a
R10mm     jours où RR ≥ 10 mm, par an                          dtRA_ge10mm           écrit
R20mm     jours où RR ≥ 20 mm                                  dtRA_ge20mm           écrit
Rnnmm     jours où RR ≥ nn mm                                  dtRA_ge{nn}mm         écrit
CDD       plus longue suite de jours où RR < 1 mm              dtxRA_lt1mm           écrit
CWD       plus longue suite de jours où RR ≥ 1 mm              dtxRA_ge1mm           écrit
PRCPTOT   cumul annuel des jours humides                       RA_ge1mm              écrit, voir b
R95pTOT   cumul annuel des jours où RR > centile 95            RA_gt95p              règle, voir c
R99pTOT   le même avec le centile 99                           RA_gt99p              règle, voir c
TN10p     % de jours où TN < centile 10 du jour calendaire     fTnA_lt10p            règle, voir d et e
TX10p     % de jours où TX < centile 10                        fTxA_lt10p            règle, voir d et e
TN90p     % de jours où TN > centile 90                        fTnA_gt90p            règle, voir d et e
TX90p     % de jours où TX > centile 90                        fTxA_gt90p            règle, voir d et e
WSDI      jours pris dans des suites d'au moins 6 jours        à écrire              voir f
          où TX > centile 90
CSDI      le même, TN < centile 10                             à écrire              voir f
GSL       saison de croissance, de la première suite de 6      à écrire              voir g
          jours où TG > 5 °C à la première, après le 1er
          juillet, où TG < 5 °C
DTR       moyenne mensuelle de TX − TN                         à écrire              voir h
SDII      pluie moyenne des jours humides (RR ≥ 1 mm)          à écrire              voir i
```

Ce que la lecture fait apparaître :

- **a.** L'ETCCDI cumule sur les 5 jours qui finissent au jour k, card
  sur 5 jours centrés. Les fenêtres sont les mêmes, sauf aux bords de la
  période : le maximum n'en diffère qu'aux bords.
- **b.** La formule de `PRCPTOT` est une image que la lecture n'a pas
  rendue. Le jour humide est défini ailleurs sur la page par RR ≥ 1 mm.
- **c.** Le centile 95 se prend sur les seuls jours humides (RR ≥ 1 mm)
  de 1961-1990. Le registre doit fixer, pour la pluie, qu'un centile se
  prend sur les jours d'au moins 1 mm, la période de base restant de la
  procédure. Le même code `R95pTOT` désigne chez ClimPACT la part de la
  pluie tombée ces jours-là, que ClimPACT nomme `R95p` le cumul.
- **d.** Le seuil est le centile du jour calendaire, sur une fenêtre
  centrée de 5 jours de 1961-1990, avec un rééchantillonnage sur la
  période de base (Zhang et al., 2005, cité par l'ETCCDI). Ce n'est pas
  un centile unique : le registre doit le fixer pour la température,
  comme le jour humide pour la pluie.
- **e.** La forme courte décidée le 2026-12-07 (`fTx90pA`, `fQ01A`) et
  la forme par condition (`fTxA_gt90p`) écrivent le même calcul, ce que
  la règle "une seule écriture par calcul" refuse. La forme courte ne
  vaut aujourd'hui qu'au-dessus du seuil, la condition en dessous. À
  trancher.
- **f.** La notion 6 de la carte : il faut une condition sur la durée
  de l'épisode (`_ge6J` a été envisagé).
- **g.** Un épisode défini par deux conditions et une date, que la
  grammaire ne sait pas écrire : un épisode du registre, comme `LF`.
- **h.** Une grandeur dérivée, l'amplitude thermique du jour (TX − TN),
  à déclarer au registre des grandeurs, comme le débit rapide `Qr`.
- **i.** La pluie se cumule, si bien que sa moyenne sur les jours
  retenus n'a pas d'écriture. Une mesure de l'intensité (cumul divisé
  par le nombre de jours), qui servirait aussi à l'intensité d'un étiage
  (déficit divisé par la durée, Fleig et al., 2006), ou un indice du
  registre.

## DRIAS, lu en entier (2026-12-08)

Le tableau des indicateurs atmosphériques du 2023-12-01 (42 lignes), puis
la page de définitions, dont les formules sont des images, lues une à
une (sources). Ce qui répond aux questions de "Où reprendre" :

- **Les centiles de pluie** se prennent sur les précipitations
  quotidiennes de l'année, sans restriction aux jours de pluie écrite :
  "90e centile des précipitations quotidiennes annuelles" (`PQ90`), de
  même le 99e (`PQ99`). Le seuil de `PFL90` est le "90e centile des
  précipitations annuelles", "pour l'année considérée" selon le tableau.
  Seul `RRR99` prend son centile sur la période de référence ("dépassent
  le 99e centile des précipitations quotidiennes de la période
  référence"). L'ETCCDI prend les siens sur les seuls jours humides de
  1961-1990 (point c plus haut) : les deux pratiques ne calculent pas la
  même chose sous un même mot.
- **Les centiles de température** sont un centile unique de la période,
  "90ème centile des TX_i", et non le centile du jour calendaire de
  l'ETCCDI. Les jours anormaux (`TXND`, `TNND`, `TNHT`) et les vagues
  (`TXHWD`, `TNCWD`) ont pour seuil la "normale quot" de 1976-2005, plus
  ou moins 5 °C, une moyenne du jour calendaire et non un centile.
- **`PFL90`** est la part de la pluie de l'année tombée les jours
  au-dessus de son centile 90 : `F90 = 100 × (Σ RR_i si RR_i ≥ RR90) /
  Σ RR_i`, en %, le dénominateur prenant tous les jours. DRIAS le nomme
  "Fraction des précipitations quotidiennes intenses". La même notion
  s'appelle "Contribution from very wet days" (`R95pTOT`) dans le
  tableau de ClimPACT et `fraction_over_precip_thresh` chez xclim, qui
  la décrit sur les jours humides. Leurs formules n'ont pas été lues :
  le dénominateur y est probablement la pluie des seuls jours humides.
- **Les opérateurs changent dans DRIAS même**, entre le tableau et la
  page de définitions : jours de gel `Tn quot < 0°C` et `TN_i ≤ 0°C`,
  jours sans dégel `Tx quot < 0°C` et `TX_i ≤ 0°C`, forte chaleur
  `Tx quot >= 35°C` et `TXi > 35°C`, `PFL90` `>` et `≥`. L'ETCCDI écrit
  `<` pour le gel. Un nom qui tait l'opérateur ne dit pas lequel de ces
  calculs il fait, ce qui confirme l'écriture des conditions décidée le
  2026-12-07.
- **Deux notions de la carte y sont calculées.** Les degrés-jours de
  chauffage, `DG17 = Σ (17 − TM_i) si TM_i < 17°C`, sont l'écart cumulé
  au seuil (notion 8), que `vd` écrit sur la température. La pluie
  moyenne des jours pluvieux (`PINT`, `RRP = (1/Nw) Σ RR_i si RR_i ≥ 1
  mm/j`) et la pluie quotidienne moyenne (`PAV`, en mm/jour) sont la
  moyenne d'une grandeur qui se cumule, le point i de l'ETCCDI (`SDII`).
- **xclim a dû séparer deux définitions dans ses noms** : depuis sa
  version 0.32, `days_over_precip_doy_thresh` et
  `fraction_over_precip_doy_thresh` prennent le centile du jour
  calendaire, "to distinguish between the WMO and ECAD definitions of
  the Rxxp and RxxpTot indices". C'est le constat de Lou, aucune règle
  tacite, fait par une bibliothèque de référence.

Les 42 indicateurs, lus dans la grammaire du 2026-12-08 et dans les
propositions de ce jour (plan de nomenclature, "Proposé en autonomie") :

```
DRIAS      définition (tableau)                      nom card         état
TAV        moyenne des Tm quot                       TA               écrit
TNAV       moyenne des Tn quot                       TnA              écrit
TXAV       moyenne des Tx quot                       TxA              écrit
TRAV       moyenne des (Tx − Tn) quot                TrA              grandeur à déclarer (h)
TXQ90      q90 des Tx quot                           Tx90pA           écrit
TXQ10      q10 des Tx quot                           Tx10pA           écrit
TNQ10      q10 des Tn quot                           Tn10pA           écrit
TNQ90      q90 des Tn quot                           Tn90pA           écrit
TXND       j où Tx ≥ normale quot + 5 °C             aucun            seuil sur la normale
TNND       j où Tn ≤ normale quot − 5 °C             aucun            idem
TNHT       j où Tn ≥ normale quot + 5 °C             aucun            idem
TXHWD      les mêmes, plus de 5 j consécutifs        aucun            idem, et notion 6
TNCWD      le même en froid                          aucun            idem
TNFD       j où Tn < 0 °C                            dtTnA_lt0C       écrit (≤ sur la page)
TXFD       j où Tx < 0 °C                            dtTxA_lt0C       écrit (≤ sur la page)
SD         j où Tx > 25 °C                           dtTxA_gt25C      écrit
TX30D      j où Tx ≥ 30 °C                           dtTxA_ge30C      écrit
TX35       j où Tx ≥ 35 °C                           dtTxA_ge35C      écrit (> sur la page)
TR         j où Tn > 20 °C                           dtTnA_gt20C      écrit
HDD        Σ (17 − Tm) les j où Tm < 17 °C           vdTA_lt17C       écrit
CDD        Σ (Tm − 18) les j où Tm > 18 °C           vdTA_gt18C       écrit
RR         cumul des PR quot                         RA               écrit
PAV        moyenne des PR quot                       iRA              mesure i, proposée
RR1MM      j où PR ≥ 1 mm                            dtRA_ge1mm       écrit
PINT       moyenne des PR des jours de pluie         iRA_ge1mm        mesure i, proposée
PN20MM     j où PR ≥ 20 mm                           dtRA_ge20mm      écrit
PFL90      part du cumul des j où PR > q90 annuel    cRA_gtR90pA      mesure c, proposée
PXCDD      max des j consécutifs où PR < 1 mm        dtxRA_lt1mm      écrit
PXCWD      max des j consécutifs où PR ≥ 1 mm        dtxRA_ge1mm      écrit
PQ90       q90 des PR quot                           R90pA            écrit
PQ99       q99 des PR quot                           R99pA            écrit
RRR99      j où RR > q99 de la référence             dtRA_gtR99p      écrit, référence en paramètre
SPI        indice standardisé de précipitation       SPI              registre d'indices
TPSPI      fréquence d'une sécheresse de retour      aucun            définition ambiguë
           supérieur à 10 ans
Rx1D       max annuel des PR quot                    RJXA             écrit
RRq99refD  non défini                                aucun            non défini
HUSAV      humidité spécifique moyenne               hors grandeurs   pas de fiche
FFQ98      4 lignes de vent                          hors grandeurs   pas de fiche
ETPC       cumul de l'ETP (Hargreaves)               ETPA             écrit, formule en procédure
```

Sur 36 indicateurs dont la grandeur est dans card et la définition
écrite, 29 se nomment, dont 3 par une mesure proposée ce jour (`i`,
`c`). TRAV demande une grandeur, les cinq seuils pris sur la normale
n'ont pas de forme, et TPSPI n'est pas assez défini pour être lu. Les seuils sur la normale ne sont pas des centiles :
un écart à la moyenne du jour calendaire, `mean-TxJ_yearday`, que la
condition devrait pouvoir nommer. Réservé, aucune fiche ne le demande.

## ClimPACT, sur ses titres (2026-12-08)

Le tableau des 63 indices de ClimPACT publié par l'OMM (version du
2023-08-18, sources) ne donne que des titres. Les définitions détaillées
sont sur le site de ClimPACT, qui n'a pas été relu. Lu dans la grammaire
et dans les propositions du jour :

- **43 s'écrivent**, avec les mesures `i` et `c` proposées, dont 23 des
  27 de l'ETCCDI. Les seuils
  libres (`TNlt2` `dtTnA_lt2C`, `TNltm20` `dtTnA_ltm20C`, `TMge10`
  `dtTA_ge10C`, `Rnnmm`, `RXdday` `R{d}JXA`), les moyennes (`TXm`
  `TxA`), et les trois degrés-jours (`HDDheatn` `vdTA_lt{n}C`,
  `CDDcoldn` et `GDDgrown` `vdTA_gt{n}C`, le même calcul sous deux noms
  selon l'usage). Dix d'entre eux reposent sur un centile dont la
  population diffère (`TX90p`, `R95pTOT` …) : ils ne sont pas des
  notations des variables de card qui prendraient leur centile sur tous
  les jours (plan de nomenclature, "Proposé en autonomie", point 3).
- **6 demandent une proposition du jour** : `WSDI`, `CSDI` et leurs
  variantes à durée libre (condition en jours), `DTR` (la grandeur
  `Tr`), `GSL` (l'épisode `GS`).
- **2 portent sur deux grandeurs à la fois** (`TXdTNd`, `TXbdTNbd`, des
  jours où `Tx` et `Tn` dépassent tous deux leur seuil) : la grammaire ne
  sait pas écrire une condition double.
- **12 vont au registre** : `SPI`, `SPEI`, et les dix indices de vagues
  de chaleur et de froid (`HWN` … `CWA`), définis par un facteur
  d'excès de chaleur qui serait un épisode du registre.

Le tableau emploie le code `CWD` pour deux indices, la plus longue suite
de jours humides (n° 46) et la durée des vagues de froid (n° 61). Un code
n'a de sens que dans sa source, même au sein d'une seule.

## Les épisodes du climat (2026-12-08)

Demandé par Lou en voyant l'abréviation `HW` (plan de nomenclature, "Ce
qui est décidé", les abréviations) : se projeter dans les variables
climatiques qui existent, et dans ce que card pourrait ajouter. Lu le
2026-12-08 : la liste des indicateurs de xclim (un tiers de la page, les
familles d'épisodes du domaine `atmos`, celles marquées "résumé" à
vérifier), la page des indices de ClimPACT, et les pages de Météo-France
sur la vague de chaleur, la canicule et la vague de froid (sources).

**Les mesures d'un épisode**, d'une source à l'autre :

```
mesure                         xclim                ClimPACT     card
nombre d'épisodes              *_frequency          HWN          rien
jours pris dans les épisodes   *_total_length       HWF, WSDI    dt, sans durée minimale
durée du plus long             *_max_length         HWD          dtx
durée moyenne                  *_mean_length        EHF-HWMD     rien
début, fin, durée d'une saison *_season_start …     GSL          start, end, dt
la grandeur sur les jours      hot_spell_max_       HWM, HWA     rien
retenus                        magnitude
```

Météo-France compte ses vagues (54 vagues de chaleur et 46 vagues de
froid depuis 1947) et donne pour chacune ses dates, sa durée et
l'indicateur le plus haut atteint.

**"Vague de chaleur" recouvre au moins six définitions.**

- ClimPACT : "3 or more days where TX > 90th percentile", d'après
  Perkins et Alexander (2013), comptée sur l'été (mai à septembre dans
  l'hémisphère nord). Une variante sur `Tn`, une autre sur le facteur
  d'excès de chaleur (Nairn et Fawcett, 2015).
- L'ETCCDI (`WSDI`) : au moins 6 jours au-dessus du centile 90 du jour
  calendaire.
- xclim : `heat_wave_*`, `Tn` > 22 °C et `Tx` > 30 °C ensemble pendant au
  moins 3 jours. `hot_spell_*`, `Tx` > 30 °C pendant au moins 3 jours.
  `heat_spell_*`, sur des moyennes glissantes de 3 jours.
- DRIAS (`TXHWD`) : `Tx` au moins 5 °C au-dessus de la normale du jour,
  plus de 5 jours.
- Météo-France : l'indicateur thermique national, moyenne des `Tn` et `Tx`
  de 30 stations. Une vague commence s'il atteint 25,3 °C un jour et
  23,4 °C au moins 3 jours, et finit quand il passe sous 23,4 °C plus de
  deux jours ou sous 22,4 °C un seul (l'article et le glossaire
  diffèrent sur le nombre de jours de la fin). La canicule est
  départementale, sur des moyennes de 3 jours des `Tn` et des `Tx`, à
  seuils par département. La vague de froid : l'indicateur au moins une
  fois sous −2 °C, pas durablement au-dessus de 0,9 °C, interrompue
  au-dessus de 2,2 °C.

La page de ClimPACT n'a pas d'indice de vague de froid, seulement `CSDI`.

**Ce que la grammaire écrit, avec deux ajouts.** Une mesure du nombre
d'épisodes, et la condition de durée minimale (point 8 des propositions,
`_ge3J`) permise aussi sur un agrégat restreint. Sur des seuils fixes,
les noms restent courts :

```
xclim                                     card
hot_spell_frequency (Tx > 30 °C, ≥ 3 j)   nTxA_gt30C_ge3J
hot_spell_total_length                    dtTxA_gt30C_ge3J
maximum_consecutive_warm_days (Tx > 25)   dtxTxA_gt25C
maximum_consecutive_dry_days (CDD)        dtxRA_lt1mm
suites sèches d'au moins 5 jours          nRA_lt1mm_ge5J
moyenne des Tx des jours de ces vagues    TxA_gt30C_ge3J
```

**Où une abréviation se justifie** (le test du 2026-12-08) :

- les saisons à règle de début et de fin : la saison de croissance
  (`GSL`), les saisons de gel et hors gel, la saison des pluies de xclim.
  Un objet par an, comme `LF`
- les vagues à seuil composé ou multiple : `WSDI` et `CSDI` (29
  caractères développés), la vague de ClimPACT, celle de xclim (deux
  grandeurs à la fois), celle de Météo-France (trois seuils), le facteur
  d'excès de chaleur. `HW` serait une abréviation à variantes, comme `LF`

**Deux sortes d'objets**, tranché par Lou le même jour (plan de
nomenclature, "Ce qui est décidé"). Une abréviation ne contient que sa
condition : c'est une classe d'épisodes, plusieurs par an, qui se mesure
par leur nombre (`n`), leurs jours (`dt`), le plus long (`x`). `LF` en
est une, comme le seront `HW` et `CW` : `startxLF-Q10JNA`,
`nLF-Q10JNA`. Un objet que la grammaire n'écrit pas porte toute sa
définition, sélection comprise, et se mesure sans `x` : `Flood`, la crue
du maximum annuel, `GS`, la saison de croissance.

**card aujourd'hui**, côté climat : des températures moyennes, des cumuls
et des jours de pluie, les suites sèches et humides, la part de neige,
l'ETP. Aucune fiche sur `Tx` ou `Tn`, donc ni gel, ni jours d'été, ni
vagues.

## Ce qui reste à faire, dans l'ordre

Fait le 2026-12-07 : la pratique française (DRIAS, Météo-France, le
SCHAPI, le Sandre, le glossaire Eau et biodiversité, GETARI), les
sources ouvertes complétées (CF, l'OMM, Olden et Poff, xclim, ClimPACT,
TOSSH), la carte des notions et la proposition. Tranché avec Lou le même
jour, et reporté dans "Ce qui est décidé" du plan de nomenclature : `f`
pour les parts, les codes établis comme notations (`CDD` et `CWD`
sortent du registre), le faux ami des centiles laissé tel quel, le nom
nu comme groupe et le suffixe comme membre sans défaut (`startLF-VCN10`,
`BFJ-Wal`, ce qui règle le point 7, le groupe étant revu le 2026-12-08
au point 1 ci-dessous), l'écriture des conditions et des
mesures. La correction du calcul de `vLF` est dans `ROADMAP.md`.

Ouvert, chacun à prendre seul, sans en ouvrir d'autre en route :

1. [x] **Les systèmes de catégories de card**, à vérifier avant de fixer
   la forme du groupe et son mot (section "Deux niveaux de notation").
   Réglé le 2026-12-08 avec Lou : le nom ne classe pas, la
   classification le fait. Les variables qui regardent la même chose
   (`startLF-VCN10`, `startLF-VCN3`, `startxQA_ltQ70`) se rangent sous
   une même notion, basses eaux, saisonnalité, début, quel que soit leur
   nom. Le thésaurus l'écrit sans rien de nouveau : la notion "début
   d'étiage" sous "basses eaux", les variables sous elle. Il manque un
   niveau de classement sous l'aspect (début, centre, fin…), déclaré
   dans la fiche avec un vocabulaire fermé, dont la forme reste à
   concevoir. `tVCN10` va sous le centre avec `centerLF-VCN10` : tous
   deux donnent la date du minimum de `VC10`, sur l'année pour le
   premier, dans le plus long épisode sous le seuil pour le second
   (méthode des deux fiches). Le groupe nommé par le nom nu (`startLF`)
   n'a plus de raison d'être. Le point 2 y perd son enjeu, le nom
   n'ayant plus à dire l'appartenance.
2. [x] **Les définitions d'étiage à seuil fixe** : des variantes du
   groupe (`startLF-Q70`) ou la forme grammaticale (`startXQJ_ltQ70`) ?
   Proposé le 2026-12-08 : la forme grammaticale, `startxQA_ltQ70`
   (plan de nomenclature, "Proposé en autonomie", point 7). Tranché par
   Lou le 2026-12-08, avec `p` partout : `startxQA_ltQ30p`.
3. [x] **Les dates du volume du débit de base.** `startBF`, `centerBF`,
   `endBF`, `dtBF` ne mesurent pas une saison : ce sont les dates où 10,
   50 et 90 % du volume annuel du débit de base sont écoulés, l'idée du
   `HFD` de TOSSH appliquée au débit de base. `BF` n'est alors qu'une
   grandeur, et ces dates demandent une forme. Leurs libellés anglais
   sont à corriger (`ROADMAP.md`). Réglé le 2026-12-08 avec Lou, avec
   `centerLF` qui donnait la date d'un minimum et non un milieu : les
   noms sont dans "Ce qui est décidé" du plan de nomenclature, avec la
   règle du grain qui en est sortie (`tBFA-Wal_50p`, `tLF-VCN10`,
   `dtRA_ge20mm`).
4. [x] **Le cumul sur les jours retenus** (`R95p`, `PRCPTOT`) : un
   agrégat restreint par une condition (`RA_gt95p`), proposé, pas
   discuté jusqu'au bout. Repris le 2026-12-08 : DRIAS et ClimPACT lus
   (sections du même nom), et ce qui en sort est proposé dans le plan de
   nomenclature, "Proposé en autonomie", points 1 à 6 et 8 à 9. Tranché
   par Lou le 2026-12-08 : les mesures `c` et `i`, le seuil nommé, les
   seuils composés entre parenthèses ("Ce qui est décidé" du plan).
5. [x] **Le nom de `vBF`**, le volume annuel du débit de base : `BFA-Wal`
   (une moyenne, en m³/s) est proposé, pas tranché. Réglé le 2026-12-08
   autrement : le calcul est juste et reste, vérifié contre l'OMM, et le
   nom devient `vBFA-Wal`, `v` étant le volume écoulé et `vd` le volume
   d'écart au seuil ("Ce qui est décidé" du plan de nomenclature).
6. [x] **Les six points de la revue de l'échantillon** (section du même
   nom) : le `J` de `Tn` et `Tx`, le sens de l'absence de `A` après `f`,
   `Flood`, les séparateurs dans les noms d'indices, les capitales
   serrées après `X`, les empilements. Le sens du `A` est réglé le
   2026-12-08 par la règle du grain, qui fait aussi tomber le `J` des
   mesures sur `Tn` et `Tx` (`dtTnA_lt0C`). Reste le `J` de la série
   elle-même (`TnJ`). Les capitales serrées sont réglées le même jour :
   le plus long épisode s'écrit `x` (`dtxRA_lt1mm`). Le reste est proposé
   le 2026-12-08 (plan de nomenclature, "Proposé en autonomie", point
   10), et tranché par Lou le même jour.
7. [x] **Le report dans le prototype** (`scripts/nomenclature/`), qui
   suit encore la grammaire du 2026-12-06. Fait le 2026-12-08, avec les
   propositions du jour : l'analyseur lit tout le corpus converti, et
   `trial.py --table` donne la table de l'étape 3 (plan de nomenclature,
   "La table de renommage"). Une copie modifiée a servi
   aux mesures de ce fichier, sans être gardée : ce qu'il faut y porter
   est décrit dans "La proposition" et dans les décisions du plan
   (`f` pour les parts et refus de `_ratio` hors des indices, unité du
   seuil vérifiée, `m` et `0`, période de retour après la condition,
   `CDD` et `CWD` hors du registre, variantes sans défaut pour `LF` et
   `BF`). S'y ajoutent les décisions du 2026-12-08 : la lettre de pas de
   temps qui dit le grain (`dtRA_ge20mm`), `x` minuscule pour le plus
   long épisode, `t` date de l'extrême et `center` retiré, les centiles
   en suffixe (`tBFA-Wal_50p`, `dtBFA-Wal_10p90p`), `v` volume écoulé et
   `vd` volume d'écart au seuil, `BF` seulement grandeur.
8. [ ] **Les points 5 et 10 du plan de nomenclature**, jamais abordés,
   puis la table de renommage (étape 3 du plan). Les deux points sont
   proposés le 2026-12-08 ("Proposé en autonomie", points 6 et 11). Le
   point 5 est tranché par Lou le même jour (la mesure `i`), le registre
   reste à relire.

### Où reprendre (fin de session du 2026-12-08)

Réglé le soir même : les six points ci-dessous ont reçu une réponse, que
Lou a relue et tranchée ("Ce qui est décidé" du plan de nomenclature).
Ce qui suit garde la trace de la question telle qu'elle se posait.

Le point 4 est ouvert, et la passe sur l'ETCCDI (section "Les 27
indices") en a fait sortir d'autres. Ce que Lou a dit, et ce qui
reste. Repris le même jour par Claude seul : les six points ont une
réponse, dans les sections "DRIAS, lu en entier" et "ClimPACT, sur ses
titres", et dans "Proposé en autonomie" du plan de nomenclature, à
relire par Lou.

1. **Se comparer d'abord à DRIAS** (Météo-France), qui compte plus pour
   Lou que l'ETCCDI : son "Tableau des indicateurs atmosphériques" du
   2023-12-01 (URL dans les sources), 42 indicateurs, à lire en entier.
   La lecture par le web rend le PDF en binaire : le télécharger, puis
   `pdftotext -layout`. Y chercher comment DRIAS prend ses centiles de
   pluie et de température (tous les jours ou les jours humides, centile
   unique ou du jour calendaire, période de référence), et comment il
   nomme la part de pluie des jours intenses (`PFL90`, "Fraction des
   précip quot intenses", relevé le 2026-12-07).
2. **Aucune règle tacite** (Lou) : un centile pris sur les seuls jours
   humides, ou sur le jour calendaire comme à l'ETCCDI (points c et d de
   la section), change le calcul. La nomenclature doit le porter, ou la
   fiche ne s'aligne pas. Forme à trouver après DRIAS.
3. **La mesure `c`, contribution au cumul** (`cRA_gt95p`, part de la
   pluie annuelle tombée les jours retenus), proposée parce que `f`
   suivi d'une condition est la part du temps. Lou d'accord si
   Météo-France calcule ou nomme à peu près ainsi : à vérifier dans
   DRIAS, qui écrit "Fraction" pour `PFL90`.
4. **La forme courte et la forme par condition** (point e de la
   section). Lou retient le nom complet partout, avec une notation
   d'affichage simple, aussi pour les fréquences de débit. La forme
   longue dit le calcul, la courte cache l'opérateur : `fQ01A` compte
   les jours où le débit est strictement au-dessus du `Q01`
   (`src/card/functions/fdc.py`, `q > lim`), soit `fQA_gtQ01`. À
   confirmer avec Lou avant de l'écrire dans "Ce qui est décidé".
5. **La période de base d'un centile** (1961-1990 à l'ETCCDI) est un
   paramètre donné à l'exécution, comme la période de référence des
   `delta-`, et n'entre pas dans le nom. Expliqué à Lou le 2026-12-08.
   Aujourd'hui `fQ01A` prend son `Q01` sur toute la chronique fournie.
6. **Les cinq indices que la grammaire n'écrit pas encore** (`WSDI`,
   `CSDI`, `GSL`, `DTR`, `SDII`, points f à i de la section), puis la
   même passe sur ClimPACT.

## Ce que cette phase suspendait

Les parts (point 4), les codes établis (point 2) et l'estimateur du
débit de base (point 7) du plan de nomenclature sont tranchés le
2026-12-07. Les points 5 et 10 restent à aborder.

## Sources

Lues le 2026-12-07. Celles marquées "par un résumé" n'ont pas été lues en
entier.

### Pratique française

- **DRIAS**, "Définition des indicateurs DRIAS-2020",
  https://www.drias-climat.fr/accompagnement/section/181, et le "Tableau
  des indicateurs atmosphériques" du 2023-12-01,
  https://www.drias-climat.fr/document/DRIAS_IndicateursDispo_atmos_2023-12-01_Pub.pdf,
  lu en entier (42 indicateurs). La page de définitions est relue le
  2026-12-08 avec ses formules, des images servies sous
  `/document/formules/` (`fraction_precipitations_quotidiennes_intenses.png`,
  `tn_i_sup_egal_0_degre.png`, dont l'image dit `TN_i ≤ 0°C`,
  `precipitations_moyennes_jours_pluvieux.png`,
  `degre_jours_chauffage.png`).
- **Météo-France**, "Canicule, pic ou vague de chaleur : quelles
  différences ?",
  https://meteofrance.com/meteo-a-z/canicule-pic-ou-vague-de-chaleur-quelles-differences,
  "Qu'est-ce qu'une vague de froid ?",
  https://meteofrance.com/meteo-a-z/quest-ce-quune-vague-de-froid, et le
  glossaire, https://meteofrance.com/meteo-a-z/glossaire, lus le
  2026-12-08. L'indicateur thermique national et ses seuils, la canicule
  départementale (IBM, sans la table des seuils), le décompte des vagues
  depuis 1947. Le document de méthode de l'indicateur n'a pas été trouvé.
- **SCHAPI**, "Données et noms des variables",
  https://hydro.eaufrance.fr/aide/donnees-et-noms-des-variables, et
  "Listing non exhaustif des analyses statistiques en hydrologie
  visualisables sur HydroPortail",
  https://hydro.eaufrance.fr/uploads/Publications/ListeAnalysesStatistiques.pdf,
  lu en entier.
- **Sandre**, dictionnaire de données du référentiel hydrométrique,
  version 2.4,
  https://www.sandre.eaufrance.fr/ftp/documents/fr/ddd/hyd/2.4/sandre_dictionnaire_HYD_2.4.pdf,
  section VI.140 "Mnémonique du seuil hydrométrique".
- **Glossaire Eau et biodiversité** (OFB), "Fréquence",
  https://glossaire.eauetbiodiversite.fr/concept/frequence.
- **GETARI** (INRAE AgroClim), bibliothèque d'indicateurs 2.0.1,
  https://agroclim.inrae.fr/getari/en/indicators.
- **Oberlin (1994)**, `dev/references/oberlin-1994.md`, "Les variates
  spécialisées".

### Normes et conventions

- **CF, conventions 1.12** (2024-12-04), sections 7.3 et 7.4,
  https://cfconventions.org/Data/cf-conventions/cf-conventions-1.12/cf-conventions.html,
  lues en partie. L'exemple 7.12 (jours de gel) change le nom standard en
  `number_of_days_with_air_temperature_below_threshold` et porte la
  statistique dans `cell_methods`.
- **CF, Guidelines for Construction of CF Standard Names** (version 1,
  2008), https://cfconventions.org/Data/cf-standard-names/docs/guidelines.html.
  Noms génériques `area_fraction`, `mass_fraction`, `volume_fraction`
  (unité `1`), `frequency` (s⁻¹). Transformation `ratio_of_X_to_Y`,
  d'unité [X]/[Y].
- **CF, table des noms standard** (version 95, 2026-09-16),
  https://cfconventions.org/Data/cf-standard-names/current/build/cf-standard-name-table.html,
  lue en partie, et les trois familles de noms
  `number_of_days_with_…_above_threshold`,
  `spell_length_of_days_with_…_above_threshold`,
  `fraction_of_time_with_…_above_threshold`.
- **CF, issue 308 du dépôt des vocabulaires**, "Standard names for
  climate indicators based on thresholds",
  https://github.com/cf-convention/vocabularies/issues/308, ouverte le
  2026-04-28, toujours ouverte. Elle propose des noms en
  `strictly_above_threshold` et `at_or_above_threshold`, "to avoid
  ambiguity as to whether the threshold value itself is included", et
  déprécie les anciens. Unités : `1` pour un nombre de jours, `day` pour
  une longueur d'épisode.
- **ETCCDI, les 27 indices**,
  https://etccdi.pacificclimate.org/list_27_indices.shtml, relue en
  entier le 2026-12-08 (page mise à jour le 2009-09-15). Les formules de
  DTR, SDII, R95pTOT, R99pTOT et PRCPTOT sont des images, non lues.
- **ClimPACT, tableau des indices** publié par l'OMM, version du
  2023-08-18,
  https://etrp.wmo.int/pluginfile.php/47030/mod_resource/content/6/climpact_indices_table_updated18Aug2023.pdf,
  lu en entier le 2026-12-08 (titres seulement).
- **climdex.pcic** (PCIC), `climdex.cdd(ci, spells.can.span.years =
  TRUE)` : par défaut, une suite de jours secs continue d'une année sur
  l'autre, comme fclimdex,
  https://rdrr.io/cran/climdex.pcic/man/climdex.cdd.html, par un résumé.
- **xclim**, journal de la version 0.32.0, par la documentation de la
  version 0.36.0, https://xclim.readthedocs.io/en/v0.36.0/indicators.html,
  par un résumé : `days_over_precip_doy_thresh` et
  `fraction_over_precip_doy_thresh` séparent les définitions de l'OMM et
  de l'ECAD.
- **ClimPACT (ET-SCI)**, https://climpact-sci.org/indices/. Opérateurs
  `ge`, `gt`, `lt` dans les codes (`TXge30`, `TNlt2`), `m` pour un seuil
  négatif (`TNltm2`, lu dans son titre "TN below -2 °C"), `p` pour un centile pris comme seuil, `t` pour la
  valeur du centile (`TX95t`). `HWN` nombre de vagues de chaleur, `HWF`
  nombre de jours qui y participent, `HWD` longueur de la plus longue.
  Relue le 2026-12-08 pour les vagues : `Tx90-HWN` "3 or more days where
  TX > 90th percentile" sur l'été, `HWM` la température moyenne des
  vagues, `HWA` le pic de la plus chaude, les variantes `Tn90` et `EHF`.
  Pas d'indice de vague de froid sur la page.
- **ISO 80000-1:2022**, annexe A "Terms in names for physical
  quantities". Sa structure est vérifiée sur la table des matières du
  projet ISO/DIS 80000-1 (A.2 "Coefficients, factors", A.3 "Parameters,
  numbers, ratios"), son contenu lu par Glavič, "Review of the
  International Systems of Quantities and Units Usage", Standards 1
  (2021), https://doi.org/10.3390/standards1010002. Le texte de la norme
  n'a pas été lu.
- **OMM, Manual on Low-flow Estimation and Prediction**, WMO-No. 1029
  (2008),
  https://old.wmo.int/extranet/pages/prog/hwrp/publications/low-flow_estimation_prediction/WMO%201029%20en.pdf.
  Tableau 1.1, section 5.2 (`BFI`), section 8 (déficits : durée, volume,
  intensité, `MaxD`, `SumD`, `MaxV`, `SumV`).
- **CDC, Principles of Epidemiology**, leçon 3, section 1,
  https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section1.html.

### Hydrologie et climat

- **Fleig, Tallaksen, Hisdal et Demuth (2006)**, "A global evaluation of
  streamflow drought characteristics", HESS 10,
  https://hess.copernicus.org/articles/10/535/2006/, lu le 2026-12-08
  dans le PDF. Méthode du seuil, regroupement des épisodes proches. Les
  caractéristiques d'un épisode : "the start of the drought, ti, drought
  duration, di, deficit volume or severity, vi, and the minimum flow
  occurring during the drought event, Qmin,i". La date de ce minimum n'y
  figure pas.
- **Olden et Poff (2003)**, "Redundancy and the choice of hydrologic
  indices for characterizing streamflow regimes", River Research and
  Applications 19, 101-121, lus à travers le manuel de référence
  d'EflowStats 5.2.0 (USGS),
  https://github.com/DOI-USGS/EflowStats/blob/main/docs/Reference_Manual_EflowStats.md.
- **xclim**, liste des indicateurs,
  https://xclim.readthedocs.io/en/stable/user_api/indicator_list.html,
  lue en partie, puis le 2026-12-08 sur un tiers de la page : les
  familles d'épisodes du domaine `atmos` (`heat_wave_*`, `hot_spell_*`,
  `heat_spell_*`, `maximum_consecutive_*`, `freezethaw_spell_*`,
  `frost_season_length`, `frost_free_season_*`, `growing_season_*`,
  `rain_season`), signatures lues dans la page. `cold_spell_*`,
  `warm_spell_duration_index`, `dry_spell_*` et `wet_spell_*` ne sont lus
  que dans un résumé, à vérifier. Les collections `icclim`, `anuclim` et
  les domaines `land` et `seaIce` ne sont pas lus.
- **Perkins et Alexander (2013)**, "On the measurement of heat waves", J.
  Climate 26, 4500-4517, https://doi.org/10.1175/JCLI-D-12-00383.1, cité
  par ClimPACT pour ses vagues de chaleur, pas lu.
- **Nairn et Fawcett (2015)**, "The excess heat factor: a metric for
  heatwave intensity and its use in classifying heatwave severity",
  https://doi.org/10.3390/ijerph120100227, cité par ClimPACT, pas lu.
- **Addor et al. (2017), CAMELS**, HESS 21, 5293-5313,
  https://hess.copernicus.org/articles/21/5293/2017/, tableaux 2 et 3,
  lus dans le texte XML de l'article, puis le PDF le 2026-12-08.
  `hfd_mean` : "date on which the cumulative discharge since 1 October
  reaches half of the annual discharge", d'après Court (1962). L'article
  le dit "frequently used to quantify the impacts of climate change on
  the hydrology of snow-dominated catchments", en citant Court (1962) et
  Stewart, Cayan et Dettinger (2005), J. Climate 18, 1136-1155. Ces deux
  articles n'ont pas été lus, leurs éditeurs refusant l'accès.
- **TOSSH**, https://tosshtoolbox.github.io/TOSSH/p2_signatures.html et
  son code. `HFD_mean` (catégorie "Timing", en jour de l'année) : le jour
  où le débit cumulé depuis le début de l'année hydrologique atteint la
  moitié du total annuel
  (https://tosshtoolbox.github.io/TOSSH/_static/matlab/TOSSH_code/TOSSH/TOSSH_code/signature_functions/sig_HFD_mean.html).
  `HFI_mean`, "half flow interval", en jours, dont le calcul n'a pas été
  lu.
- **Berghuijs, Woods et Hrachowitz (2014)**, "A precipitation shift from
  snow towards rain leads to a decrease in streamflow", Nature Climate
  Change 4, 583-586, https://doi.org/10.1038/nclimate2246, par un résumé
  et le résumé EGU2014-1782 des auteurs.
- **Hofmeister, Siegmund et Holt**, "Shorter identifier names take longer
  to comprehend", Empirical Software Engineering 24 (2019), 417-443,
  https://doi.org/10.1007/s10664-018-9621-x, par un résumé, et leur étude
  de 2016, https://www.se.cs.uni-saarland.de/publications/docs/HSH16.pdf,
  par un résumé.
