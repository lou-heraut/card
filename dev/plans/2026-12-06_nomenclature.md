> **Statut : en cours, ouvert le 2026-12-06.** Fixer une fois pour toutes
> les règles qui nomment une variable de card, avant que les adresses du
> thésaurus ne figent les noms (`dev/plans/2026-12-06_stable-identifiers.md`
> attend ce plan). Direction validée par Lou le 2026-12-06
> (`dev/decisions.md`, "La nomenclature d'abord"), inventaire fait
> (`dev/audits/2026-12-06_nomenclature.md`). Les décisions sont dans "Ce
> qui est décidé", dans l'ordre où elles ont été prises, la recherche qui
> les fonde dans `dev/plans/2026-12-07_grammar-review.md`. Le 2026-12-08,
> Lou a relu les propositions de Claude et tranché les points 1 à 13, en
> les élargissant : le nom suit la grammaire partout (`VCN10`, `BFI` et
> `fQ01A` deviennent des notations d'affichage), `p` pour tous les
> quantiles, les seuils composés entre parenthèses, les abréviations
> (`LF`, classe d'épisodes que `x` sélectionne), les mesures `n`, `c` et
> `i`, puis le registre, où `inputs.yaml` se fond, le retrait des
> fiches qui regroupent des variables, et `alt_variable`, la notation
> d'affichage. **L'application est suivie dans
> `dev/plans/2026-12-08_nomenclature-application.md`**, à reprendre là,
> en commençant par le report des décisions dans le prototype
> (`scripts/nomenclature/`, "Ce que le prototype doit reprendre"). La
> section "La proposition" date d'avant ces
> décisions, et en cas d'écart "Ce qui est décidé" fait foi. La norme en
> vigueur reste `dev/nomenclature.md` jusqu'à sa révision. Ce fichier
> reste en place une fois terminé, avec son état ici.

# Une nomenclature qui tienne

## Le problème, et pourquoi il revient

La grammaire d'Oberlin donne un sigle par position : grandeur, pas de
temps, représentativité, saison (`dev/nomenclature.md`). card y ajoute
deux règles :

- la moyenne ne s'écrit pas, c'est le "fantôme"
- un sigle sans lettre de saison `A` désigne un régime, donc une courbe
  ("Régime = pas de `A` = sortie `curve`")

Ensemble, elles donnent le même sigle à deux choses. `QJ` est la série
des débits journaliers, celle que contient `QJXA`, et c'est aussi le
régime moyen par jour de l'année. De même, `QM` est la série mensuelle
dans `QMNA`, et le régime mensuel comme fiche. Le SCHAPI emploie `QJ`
pour la série (`dev/plans/2026-08-14_thesaurus.md`, "Deux faux amis").

D'où vient l'état actuel :

- `QM` et `QJC10` viennent du paquet R
- `QJ`, le régime moyen, a été créé le 2026-07-23 par symétrie, quand
  `median-QJ` est devenu `QJD` (`dev/renaming.md`)
- l'entrée des fiches s'appelle `Q`, sans pas de temps

Lou doute que le parallèle avec `mean-RMA_month`, le régime mensuel des
pluies nommé par un préfixe, soit la bonne incohérence à corriger. À
vérifier, pas à présumer. L'inventaire y répond : les deux calculs ne
diffèrent que par le poids des mois incomplets, et un seul est gardé,
`mean-QM_month` ("Ce qui est décidé").

## Ce qui est décidé

Dans l'ordre où les décisions ont été prises. Une décision remplacée le
dit en tête, en gras, et renvoie à celle qui la remplace.

- Une seule famille de variables (`dev/decisions.md`). Séries de base et
  valeurs calculées se nomment par la même grammaire.
- Les séries de base prennent leur sigle dans la grammaire : `QJ` pour le
  débit journalier.
- Les régimes qui occupent ces sigles changent de nom.
- `QM` redevient le débit mensuel : la série d'une valeur par mois, pour
  tous les mois de toutes les années. `QM_jan` en garde les valeurs de
  janvier, une par année. C'est ce qu'entendent les hydrologues (Lou,
  2026-12-06). Le régime mensuel actuel prend un autre nom, et la même
  règle donne `RM_month`, `TS_season`, `QS_JJASO` (point 1 plus bas).
- **Remplacé le 2026-12-08** : `p` partout, au sens du non-dépassement
  (plus bas).
  Le sens d'un quantile suit sa discipline, et le nom le montre (Lou,
  2026-12-06). En hydrologie, `Q90` est l'étiage, débit dépassé 90 % du
  temps, et les noms des débits classés restent (`Q90`, `Q10A`, `fQ01A`).
  Pour les grandeurs dont la discipline parle en centiles (température,
  pluie), le nombre est suivi de `p` (`T90pA`, centile 90, chaud). Le
  registre fixe le sens de chaque grandeur, si bien qu'un même chiffre
  n'a qu'une écriture (`Q10p` est refusé, c'est `Q90`). La notation du
  SCHAPI, en non-dépassement (`QJ0,1`), reste une correspondance.
- **Remplacé le 2026-12-08** : `VC10` devient `Q10J` (plus bas).
  La moyenne glissante du débit garde le nom `VC10`, qui se lit dans sa
  famille (`VC10`, son minimum annuel `VCN10`, sa date `tVCN10`). `Q10J`,
  proposé d'abord, se confondait avec `Q10` (Lou, 2026-12-06).
- Les quantiles non entiers (le `DCE` du Sandre, 2,74 %) restent une
  limite acceptée : la courbe `FDC` les donne tous, et une écriture comme
  `Q2.74` ou en jours par an pourra venir si le besoin se présente (Lou,
  2026-12-06).
- **Remplacé en partie le 2026-12-08** : `VCN10` devient la notation de
  `Q10JNA` (plus bas).
  Nos noms de variables s'alignent sur ceux du SCHAPI. `VCN10` reste,
  HydroPortail l'affichant toujours (Lou, 2026-12-07).
- Le mois, revu le 2026-12-07 (Lou). La série mensuelle, intermédiaire
  aujourd'hui, prend le nom de la grammaire : `QMA` devient `QM`, et de
  même `RM`, `RlM`, `RsM`, `TM`, `ETPM`. La série éclatée par mois perd
  son `A` : `QMA_month` devient `QM_month` (membres `QM_jan` …), de même
  pour la pluie, la température et l'ETP, et `delta-QMA_month_H` devient
  `delta-QM_month_H`. Les fiches de seuils et d'épisodes par mois
  (`dtRMA20mm_month`, `dtCDDMA_month` …) suivent aussi, pour la part qui
  tient au mois. Le régime mensuel est `mean-QM_month`, en deux étapes :
  le débit de chaque mois, puis sa moyenne sur la période. Chaque année
  y pèse pareil, ce qui tient le mieux face aux lacunes, et c'est le
  `Qjanvier(Moyen)` du SCHAPI comme le calcul de la pluie et de la
  température. La fiche `QM` le devient : ses valeurs bougent à la marge,
  et elle donne douze membres (`mean-QM_jan` …) au lieu d'une courbe.
  `mean-QJ_month`, la moyenne directe des débits journaliers, n'est pas
  gardé.
- Le régime moyen par jour de l'année, revu le 2026-12-07 (Lou).
  L'actuel `QJ` devient `mean-QJ_yearday`. `QJC10` devient
  `mean-VC10_yearday`, calculé comme le nom le dit (pour chaque jour de
  l'année, la moyenne des `VC10`), aux valeurs pratiquement inchangées :
  son `C10` faisait lire un débit sur 10 jours, de la famille de `VCN10`.
- Les régimes médians, revus le 2026-12-07 (Lou). `QJD` devient
  `median-QJ_yearday`, sans changer de valeurs. `QJDC10` devient
  `median-VC10_yearday`, calculé comme le nom le dit (pour chaque jour de
  l'année, la médiane des `VC10`) : ses valeurs changent, la médiane ne
  commutant pas avec la moyenne glissante, et sa fiche passe en version
  majeure. Sa `statistic` devient `median`, l'opération finale n'étant
  plus le lissage.
- Les saisons suivent le mois, revu le 2026-12-07 (Lou) : `QSA` devient
  `QS`, `QSA_season` devient `QS_season` (membres `QS_DJF` …),
  `mean-QSA_season` devient `mean-QS_season`, `QSA_JJASO` devient
  `QS_JJASO`, et de même pour la pluie, la température, l'ETP et
  `delta-QS_season_H`. Les régimes saisonniers se calculent déjà en deux
  étapes : aucune valeur ne change. Les indices par saison (`Bias_season`,
  `CRS_season`, `epsilon_R_season` …) gardent leur nom.
- Deux sortes de fenêtres, revues le 2026-12-07 (Lou). Une fenêtre du
  calendrier découpe l'année et s'écrit par ses mois (`_DJF`, `_JJASO`).
  Une fenêtre d'un objet hydrologique cherche un phénomène : elle porte un
  nom, et le registre donne ses dates et son but. `_summer` (du 1er mai
  au 30 novembre) et `_winter` (du 1er novembre au 30 avril) sont les
  fenêtres de l'étiage estival et de l'étiage hivernal, et gardent leur
  nom. Leur chevauchement en novembre est voulu (`dev/decisions.md`).
  D'autres fenêtres d'étude hydrologique pourront s'ajouter au registre.
- Les séries de base prennent leur pas de temps, revu le 2026-12-07
  (Lou) : `QJ`, `RJ`, `RlJ`, `RsJ`, `TJ`, `ETPJ`. Les rôles restent
  `_obs` et `_sim` (`QJ_obs`, `QJ_sim`). Le nom d'une place dit son rôle
  dans la formule : le KGE, le NSE et le biais comparent une simulation à
  des observations, et les fonctions de card prennent `obs` et `sim`
  (`src/card/functions/performance.py`). L'origine réelle d'une série
  est portée par la procédure. `_ref`, proposé d'abord, ne disait rien de
  précis, et aurait repris le mot de la période de référence des
  `delta-`, une autre notion. `Q_lim` et `S` ne changent pas. Un rôle
  pour comparer des simulations entre elles pourra s'ajouter le jour où
  une fiche le demande. Les critères employés jusqu'ici comparent des
  observations à une simulation, et l'usage dit "comparaison obs/sim"
  mais "changement par rapport à la référence" (Lou, 2026-12-07) : le mot
  de ce rôle se choisira alors.
- La pluie suit la grammaire, et les codes de l'ETCCDI deviennent des
  notations dans `alignments.yaml`, comme ceux du SCHAPI (Lou,
  2026-12-07) : `RCXA1` devient `RJXA` (`Rx1day`), `RCXA5` devient
  `R5JXA` (`Rx5day`), `RC5` devient `R5J`, `dtRA20mm` devient
  `dtRA_ge20mm` (règle du grain, 2026-12-08). Chaque code se vérifie sur la liste de l'ETCCDI avant
  d'entrer, `R20mm` compris. Une condition écrit toujours son opérateur,
  `_ge`, `_gt`, `_le` ou `_lt` (plus grand ou égal, plus grand, plus
  petit ou égal, plus petit) : le corpus emploie déjà `≥`, `≤` et `<`, et
  sur une pluie mesurée au dixième de millimètre, `≥` et `>` ne comptent
  pas les mêmes jours.
- **Remplacé en partie le 2026-12-08** : le registre nomme aussi des
  abréviations, et `BFI` devient `fBF-Wal` (plus bas).
  Les codes établis sont des notations, jamais des noms, après la prise
  de recul (Lou, 2026-12-07, `dev/plans/2026-12-07_grammar-review.md`) :
  ils se contredisent d'une source à l'autre (`CDD` est un nombre de
  jours secs pour l'ETCCDI, des degrés-jours pour DRIAS). Un registre ne
  nomme que ce que la grammaire ne sait pas écrire, sauf exception écrite
  avec sa raison (`BFI`). `CDD` et `CWD` sortent donc du registre des
  épisodes : `dtCDDA` devient `dtxRA_lt1mm`, `dtCWDA` `dtxRA_ge1mm`, et
  `CDD`, `CWD`, `PXCDD`, `PXCWD` sont leurs notations. Cela remplace ce
  que le point suivant disait de `CDD` et `CWD`.
- **Complété le 2026-12-08** : `LF` devient une classe d'épisodes, que
  `x` sélectionne (plus bas).
  Les épisodes, revus le 2026-12-07 (Lou). `LF`, `Flood`, `CDD`, `CWD` et
  `BF` (la saison des écoulements lents) gardent leur nom, définis au
  registre. `dtCDDA` devient `dtCDD`, `dtCWDA` devient `dtCWD` : un
  épisode donne déjà une valeur par an. Le jour même, `CDD` et `CWD`
  sortent du registre (point précédent), et ce que `BF` désigne est
  repris (voir la prise de recul). Le 2026-12-08, `BF` ne désigne plus
  que la grandeur et `center` sort de la grammaire (les dates, plus
  bas). Un soudé garde sa nature d'un épisode à l'autre (`start`, `end`
  et `t` sont des dates, `dt` une durée, `v` un volume), sa définition
  dépend de l'épisode, comme pour les fenêtres. `Flood` reste : c'est un événement, la crue du maximum
  annuel, quand `LF` est une période, les basses eaux sous un seuil.
  `HF` est réservé au vrai symétrique de `LF`, la période de hautes eaux
  au-dessus d'un seuil, le jour où une fiche la mesurera.
- **Remplacé le jour même** par le point suivant.
  Les parts et `BFI`, revus le 2026-12-07 (Lou), puis **rouverts le même
  jour** : les mots fraction, rapport et fréquence se reprennent à partir
  des normes et de la recherche, avant toute décision. `f` reste la fréquence
  des jours, comme dans `fQ01A`, et ne sert pas aux parts. La part d'une
  grandeur partielle dans sa grandeur mère s'écrit par le suffixe
  `_ratio`, que le registre relie à la mère, et la convention des
  quantiles distingue la chronique de l'année : `Rl_ratio` et `Rs_ratio`
  sur la chronique (inchangés), `RlA_ratio` et `RsA_ratio` chaque année
  (aujourd'hui `RAl_ratio`, `RAs_ratio`). Aucune valeur ne change : la
  part reste un rapport de volumes. `BFI` reste le nom, sigle de la
  littérature : exception écrite au registre, son `I` est celui d'index
  et non l'instantané, et `BF_ratio` est refusé avec un renvoi à `BFI`.
  Les soudés restent soudés, sans tiret : devant le nom, le tiret marque
  une réduction sur la chronique, après, une variante ou une période de
  retour. Le grain du résultat est dit par la lettre de pas de temps
  (règle du grain, 2026-12-08).
- **Remplacé en partie le 2026-12-08** : `fQ01A` devient `fQA_gtQ99p`,
  `BFI` devient `fBF-Wal` (plus bas).
  Les parts, reprises après la prise de recul (Lou, 2026-12-07). `f` est
  une fraction, la part d'un tout : du temps quand une condition ou un
  quantile suit (`fQ01A`, inchangé), de la grandeur mère quand une
  grandeur partielle suit. `Rl_ratio` et `Rs_ratio` deviennent `fRl` et
  `fRs` (sur la chronique), `RAl_ratio` et `RAs_ratio` deviennent `fRlA`
  et `fRsA`. `_ratio` reste aux rapports de deux grandeurs distinctes
  (`QR_ratio`, `STD_ratio`). Ce qui l'emporte sur la décision du matin :
  CF, l'OMM et la norme ISO 80000-1 réservent "fraction" à la part d'un
  tout, et `_ratio` aurait eu deux sens. `BFI` reste le nom, `fBF` est
  refusé avec un renvoi.
- **Noms remplacés le 2026-12-08**, la règle tient : `startxLF-Q10JNA`,
  `txLF-Q10JNA`, `fBF-Wal` (plus bas).
  Une définition parmi d'autres d'une même notion se nomme par un suffixe
  de variante, sans membre par défaut (Lou, 2026-12-07). Le nom ne classe
  pas : ce qui réunit les définitions d'une notion est la classification
  (Lou, 2026-12-08, point 1 de la prise de recul). La définition
  actuelle du début d'étiage est `startLF-VCN10` : le plus long épisode où `VC10` reste
  sous le maximum des `VCN10`. La variante nomme le minimum annuel dont
  le maximum sert de seuil, et la série comparée est celle dont il est le
  minimum. D'autres viendront sans rien changer (`startLF-VCN3`, que le
  SCHAPI préfère, `startLF-QJNA`), et de même pour `endLF`, `dtLF`,
  `vLF`, et pour `centerLF`, devenu `tLF-VCN10` (les dates, plus bas). Le débit de base suit la même règle : `BFJ-Wal` et
  `BFJ-LH`, `BFI-Wal` et `BFI-LH`, aucune méthode n'étant privilégiée.
  Cela tranche le point 7.
- L'écriture des conditions et des mesures (Lou, 2026-12-07). Une mesure
  reste collée au nom (`startLF-VCN10`, `dtRA_ge20mm`), et devant un
  tiret, c'est une réduction sur la chronique. Le grain du résultat est
  dit par la lettre de pas de temps, et non par la mesure (règle du
  grain, 2026-12-08). L'opérateur s'écrit `lt`, `le`, `gt` ou `ge`, collé au seuil
  (`_ltQ70`, `_ge20mm`), comme chez ClimPACT et xclim. Le seuil fourni
  reste `lim` en minuscule et le seuil négatif s'écrit `m` (`_ltm2C`,
  comme `TNltm2`) : la casse d'un jeton ne dépend pas de sa position,
  même si `_ltlim` se lit moins bien.
- **Écriture remplacée le 2026-12-08**, le faux ami tient :
  `fTxA_gtTx90p` (plus bas).
  Le faux ami des centiles reste (Lou, 2026-12-07) : dans card, `Tx90pA`
  est la valeur du centile 90 de `Tx`, quand le `TX90p` de l'ETCCDI est
  la part des jours au-dessus, que card écrit `fTx90pA`. Les codes de
  l'ETCCDI sont des étiquettes, pas une grammaire. Le registre le note.
- **Remplacé en partie le même jour** : `fQ01A` devient `fQA_gtQ99p`, et
  `VCN10` n'est plus un nom (plus bas).
  Le grain du résultat (Lou, 2026-12-08). La lettre de pas de temps qui
  suit la grandeur dit le grain du résultat : `A` une valeur par an, `M`
  par mois, `J` par jour, aucune lettre pour la chronique entière. La
  série journalière est sous-entendue, comme dans `QA`, `QM`, `Q90A` et
  `Q90`. Le grain de la série ne s'écrit que devant une statistique,
  comme chez Oberlin (`QJXA`, `QMNA`). Une condition porte toujours sur
  les valeurs journalières. D'où `dtRA_ge20mm`, `dtxRA_lt1mm`,
  `fRA_ge1mm`, `dtTnA_lt0C`, et `fQ01A`, `fRlA`, `fRl` inchangés. Les
  épisodes du registre (`startLF-VCN10`) et les sigles du Sandre
  (`VCN10`) gardent leur `A` sous-entendu. Cela remplace "collé, c'est
  une valeur par an" du 2026-12-07 : ni `t`, ni `dt`, ni `f` ne disent le
  grain, et le `A` ne dit plus qu'une chose.
- **Nom remplacé le même jour** : `tLF-VCN10` devient `txLF-Q10JNA`
  (plus bas).
  Les dates de l'étiage et du débit de base (Lou, 2026-12-08, point 3 de
  la prise de recul). `t` est la date de l'extrême : du maximum dans
  `tQJXA`, du minimum dans `tVCN10`, du minimum de l'épisode dans
  `tLF-VCN10`, qui remplace `centerLF`. Ce dernier donnait la date du
  minimum de `VC10` dans le plus long épisode sous le seuil, pas un
  milieu. `start`, `end`, `dt` et `vd` restent les caractéristiques de
  l'épisode `LF`. Les dates du débit de base ne sont pas un épisode : ce
  sont les centiles du calendrier de son écoulement annuel, chaque jour
  pesant son débit. `startBF`, `centerBF` et `endBF` deviennent
  `tBFA-Wal_10p`, `tBFA-Wal_50p` et `tBFA-Wal_90p`, et `dtBF` devient
  `dtBFA-Wal_10p90p`. Un centile s'écrit nombre puis `p`, comme `T90p`.
  Il n'a pas d'opérateur, la fonction retenant le jour le plus proche du
  pourcentage visé (`snowmelt_timing`, `src/card/functions/baseflow.py`).
  `BF` ne désigne plus que la grandeur, et `center` sort de la
  grammaire. La date du demi-écoulement est le `hfd_mean` de CAMELS et
  le `HFD_mean` de TOSSH sur le débit total, que `tQA_50p` écrirait.
  Les libellés anglais de ces fiches parleront de débit de base, et non
  plus d'étiage.
- Le nom est exact, la notation d'affichage est simple (Lou,
  2026-12-08). Le nom dit le calcul sans ambiguïté, quitte à être long
  (`dtBFA-Wal_10p90p`). Chaque fiche pourra déclarer en plus une
  notation d'affichage, plus courte et assumée moins précise, pour les
  graphiques et le suivi, à côté des notations des autres référentiels
  (`src/card/alignments.yaml`). Sa forme est fixée le même jour, sous le
  nom `alt_variable` (point 13 des propositions, plus bas).
- Le plus long épisode s'écrit `x`, en minuscule, collé à la mesure
  (Lou, 2026-12-08) : `dtxRA_lt1mm`, `startxQA_ltQ70`. Ce n'est pas la
  statistique `X` de `QJXA` mais le choix d'un épisode : pour `dt` il
  revient au maximum, pour `start` non. Les mesures sont en minuscules,
  le cœur commence par la majuscule de la grandeur, et l'œil coupe entre
  les deux (`dtxTxA_gt25C`). Des tirets entre les étapes ont été
  envisagés (`median-start-x-QA`) et écartés : le tiret marque déjà une
  réduction sur la chronique, une variante et une période de retour.
- **Nom remplacé le même jour** : `vdLF-VCN10` devient `vdxLF-Q10JNA`
  (plus bas).
  Le volume écoulé et le volume d'écart au seuil (Lou, 2026-12-08, point
  5 de la prise de recul). Le calcul de `vBF` est juste, unité comprise :
  c'est le `Vbase` de la procédure du BFI de l'OMM, "the sum of the daily
  base-flow values multiplied by the timespan in seconds per day"
  (WMO-No. 1029, 2008, section 5.2, étape g), sur l'année hydrologique,
  en hm³. L'OMM renvoie pour le détail à Hisdal et al. (2004), chapitre
  de Tallaksen et van Lanen (2004), la source que cite la fiche. Seul le
  nom change. `v` est le volume écoulé d'un débit, `vd` le volume d'écart
  à un seuil (le déficit dessous, le dépassement dessus), qui demande une
  condition ou un épisode : ce sont les notions 7 et 8 de la carte de la
  prise de recul, et `rp` montre qu'une mesure peut tenir en deux
  lettres. `vBF` devient `vBFA-Wal` (`median-vBFA-Wal`,
  `delta-vBFA-Wal_H`), et le déficit des basses eaux s'écrit
  `vdLF-VCN10`. `vQA` serait le `Vtotal` de l'OMM. Un débit de base moyen
  annuel, en m³/s, serait une autre fiche, `BFA-Wal`.
- Le nom suit la grammaire partout où elle sait l'écrire, et le code
  établi devient la notation d'affichage (Lou, 2026-12-08, en relisant le
  point 1 des propositions, qui s'en trouve élargi). Les codes de l'ETCCDI
  l'étaient depuis le 2026-12-07, ceux du Sandre restaient des noms par
  exception. Le SCHAPI a fait ce choix : HydroPortail affiche
  `Q3J-N (VCN3)` et `QM-N (QMNA)`, la grammaire d'abord
  (`dev/plans/2026-08-14_thesaurus.md`). La moyenne glissante du débit
  s'écrit comme celle de la pluie (`R5J`) : `VC10` devient `Q10J`,
  `VCN10` devient `Q10JNA`, `VCX3` devient `Q3JXA`, et de même
  `tQ10JNA`, `Q10JNA-5`, `startLF-Q10JNA`, `max-Q10JNA`,
  `mean-Q10J_yearday`. Le `A` sous-entendu de `VCN10` sort de la règle du
  grain. `BFI-Wal` devient `fBF-Wal`, la part du débit de base dans le
  débit sur la chronique, comme `fRl`, et son `I` ne se lit plus comme
  l'instantané. Une part ou un nombre de jours écrit sa condition,
  opérateur compris : `fQ01A` compte les jours où le débit est strictement
  au-dessus du seuil (`src/card/functions/fdc.py`), et la forme de ce
  seuil suit le point 2 des propositions. `VCN10`, `BFI` et `fQ01A`
  deviennent des notations d'affichage (forme au point 13).
- Tous les quantiles sont des centiles, au sens du non-dépassement, et
  s'écrivent avec `p` (Lou, 2026-12-08). C'est le sens de la norme
  d'Oberlin (`Pq`, du minimum en `P0` au maximum en `P100`), du SCHAPI
  (`QJ0,1` pour le débit dépassé 90 % du temps) et de DRIAS (`TXQ90`).
  `Q90` devient `Q10p`, `Q10A` devient `Q90pA`, `Q50` devient `Q50p`.
  L'habitude hydrologique, dépassé n % du temps, reste dans la notation
  d'affichage (`Q90`) et dans les phrases des fiches (R3 de
  `dev/nomenclature.md`). Le `p` est obligatoire : un nombre nu se lirait
  au sens hydrologique, celui que garde l'affichage. Avec lui, un nombre
  dit toujours ce qu'il compte, `p` un centile, `J` ou `H` une fenêtre,
  `mm` ou `C` un seuil. Seule la période de retour reste nue, derrière
  son tiret (`QMNA-5`, le `QM-N(5)` du SCHAPI). Le `p` ôte aussi à `Q10J`
  sa ressemblance avec un quantile, la raison du refus du 2026-12-06.
- Ces deux décisions remplacent le sens des quantiles par discipline et
  le nom `VC10` (2026-12-06), "VCN10 reste" et `BFI` comme nom
  (2026-12-07), et le `fQ01A` inchangé des mêmes jours. Le prototype et
  la table de renommage les suivront à la fin de la relecture.
- Le seuil d'une condition, quand ce n'est pas une valeur, est le nom
  d'une variable, grandeur comprise, pour toutes les grandeurs (Lou,
  2026-12-08, point 2 des propositions) : `fQA_gtQ99p` (aujourd'hui
  `fQ01A`), `fTxA_gtTx90p`, `dtRA_gtR99p`, et `cRA_gtR90pA` pour un
  centile pris dans l'année même. La forme courte (`_gt90p`) ne servait
  qu'aux centiles de la même grandeur, pour un ou deux caractères. Le
  seuil nommé est la colonne que la fiche calcule. Un seuil qui porte
  lui-même un préfixe ou un suffixe n'a pas encore d'écriture, mesuré le
  2026-12-08 sur une copie du prototype : `mean-QA` et `QMNA` sont
  refusés, le `-5` de `QMNA-5` se lirait comme la période de retour de
  toute la variable, `_yearday` après `Tx90p` porte sur toute la variable
  sans erreur, et `R95p_ge1mm` fait deux conditions. Ces seuils composés
  se reprennent avec le point 3 des propositions, et s'écrivent entre
  parenthèses (plus bas).
- La période de retour reste un nombre sans lettre après son tiret
  (`QMNA-5`), comme au Sandre (`QMNA5`) et au SCHAPI (`QM-N(5)`) (Lou,
  2026-12-08, pour l'instant). Le tiret la marque : après lui, des lettres
  disent une variante, des chiffres une période de retour. La période de
  retour s'écrit des deux côtés, et la position dit le sens du calcul :
  derrière, le niveau pour une période donnée (`QMNA-5`), devant, la
  période pour un seuil donné (`rp-`). Une lettre (`-5rp`) aurait alourdi
  chaque niveau de retour pour un seul cas, la période de retour d'un
  seuil, qui relève des seuils composés. Avec le seuil zéro (`fQ_le0`),
  ce sont les deux nombres sans lettre de la grammaire.
- Les jours qui entrent dans un centile s'écrivent (Lou, 2026-12-08,
  point 3 des propositions). Sans autre mention, un centile se prend sur
  tous les jours de la série, comme chez DRIAS et dans card aujourd'hui.
  Une condition qui suit le centile restreint les jours qui y entrent :
  `R95p_ge1mm` est le centile des seuls jours d'au moins 1 mm, celui du
  `R95pTOT` de l'ETCCDI. `_yearday` donne un centile par jour
  calendaire : `Tx90p_yearday`, 365 valeurs, est le seuil du `TX90p` de
  l'ETCCDI, ce que son code ne dit pas. Ce que les sources traitent
  comme une option d'un même indice reste de la procédure, écrite à côté
  de la notation : la période de base (1961-1990), la fenêtre de 5 jours
  autour de chaque jour calendaire (un paramètre chez xclim et chez
  icclim), une suite sèche qui passe d'une année à l'autre (une option de
  climdex.pcic), le cumul sur cinq jours finissant ou centré. Ce que les
  sources nomment autrement est une définition, et entre dans le nom. Un
  indice de l'ETCCDI à centile n'est donc la notation que d'une variable
  qui prend son centile de la même façon. L'écriture de ces centiles
  comme seuils d'une condition est la question des seuils composés.
- Un seuil composé s'écrit entre parenthèses (Lou, 2026-12-08). Un seuil
  qui porte un préfixe ou un suffixe se délimite :
  `fTxA_gt(Tx90p_yearday)` (le `TX90p` de l'ETCCDI), `RA_gt(R95p_ge1mm)`,
  `dtTxA_gt(Tx90p_yearday)_ge6J` (le `WSDI`), `dtQA_lt(QMNA-5)`,
  `dtQA_lt(mean-QA)`. Un seuil simple reste sans parenthèses
  (`fQA_gtQ99p`), et des parenthèses autour de lui sont refusées. C'est
  l'écriture de la lignée de card : Oberlin note `m(v)`, `s(v)`,
  `Fs(QJXH)` (`dev/references/oberlin-1994.md`), le SCHAPI `QM-N(5)` et
  `QJ(Min)`. La seule voie trouvée sans symbole faisait aller le seuil
  jusqu'au bout du nom. Le sens y dépendait de la position : un
  `_summer` ajouté à la fin changeait le seuil et non la variable, et
  stase ajoute lui-même le mois ou la saison à la fin des colonnes
  (`src/stase/extraction.py`). Éprouvé le 2026-12-08 sur une copie du
  prototype mise aux décisions du jour : les 487 noms du corpus et les
  cas d'extension se lisent. Un nom à parenthèses passe dans un lien du
  site, une fiche YAML, une colonne pandas et une adresse du thésaurus,
  et demande des guillemets dans un terminal. En réserve, aucune fiche
  n'en ayant besoin aujourd'hui.
- Un nom du registre est ce que la grammaire ne sait pas écrire, ou une
  abréviation (Lou, 2026-12-08). Une abréviation est définie par sa forme
  développée, que le registre écrit et que la machine connaît, et la
  forme longue est refusée comme doublon. Elle se justifie quand elle
  remplace un morceau de nom répété dans une famille de variables, et que
  la forme développée est longue, quelle que soit la discipline. `LF` en
  est une : `startLF-Q10JNA_summer` abrège
  `startxQ10JA_le(max-Q10JNA_summer)_summer`. Elle a un paramètre (le
  minimum annuel), cinq mesures, des fenêtres et des préfixes, et la
  fenêtre s'y écrit une fois pour l'épisode et pour son seuil. Sa forme
  développée demande deux règles que la grammaire n'a pas encore, à
  écrire avec le registre : une moyenne glissante suivie du grain
  (`Q10JA`), et `tx` suivi d'une statistique, la date de l'extrême dans
  le plus long épisode. `CDD` et `CWD` ne passent pas le test : forme
  développée courte (`dtxRA_lt1mm`), une seule mesure d'usage, et `CDD`
  désigne des degrés-jours chez DRIAS. Cela remplace "un registre ne
  nomme que ce que la grammaire ne sait pas écrire" du 2026-12-07, une
  généralisation de Claude que Lou n'avait pas posée comme règle.
- Le nombre d'épisodes est une mesure, `n`, collée (Lou, 2026-12-08,
  après la projection sur les épisodes du climat,
  `dev/plans/2026-12-07_grammar-review.md`) : `nTxA_gt30C_ge3J`, le
  `hot_spell_frequency` de xclim, `nRA_lt1mm_ge5J`. C'est la mesure de
  base des sources (`*_frequency` chez xclim, `HWN` chez ClimPACT, les
  vagues que compte Météo-France), et card n'en avait pas. Le préfixe
  `n-` compte les années sur la chronique (`n-QJXA-10`) : le même geste à
  deux niveaux, la position dit lequel, comme `rp-` et `-5`. `nx` est
  refusé, le plus long épisode étant un seul.
- Une abréviation ne contient que sa condition, et la sélection d'un
  épisode s'écrit dans le nom (Lou, 2026-12-08). `LF` désigne tous les
  épisodes de l'année où la moyenne glissante reste sous son seuil,
  rebonds compris, et `x` choisit le plus long, comme pour une suite
  sèche : `startxLF-Q10JNA`, `endxLF-Q10JNA`, `dtxLF-Q10JNA`,
  `txLF-Q10JNA` (la date du minimum dans le plus long épisode, aujourd'hui
  `centerLF`), `vdxLF-Q10JNA`. Sans `x`, la mesure porte sur tous les
  épisodes : `nLF-Q10JNA` compte les épisodes sous le seuil, donc les
  rebonds d'étiage, et `dtLF-Q10JNA` les jours sous le seuil dans
  l'année. Le code sépare déjà les deux : `apply_threshold` reçoit la
  condition d'un côté, la sélection de l'autre, et les 46 appels des
  fiches `LF` écrivent `select: longest` (`src/card/functions/threshold.py`).
  `dtLF-Q10JNA` se calcule avec `select: all`, `nLF` demande d'ajouter le
  nombre d'épisodes à la fonction. Un objet du registre que la grammaire
  n'écrit pas porte toute sa définition, sélection comprise : `Flood`,
  l'épisode qui contient le maximum annuel du débit rapide, et `GS`, la
  saison de croissance. Les vagues de chaleur et de froid (`HW`, `CW`),
  abréviations à variantes comme `LF`, et `GS` sont en réserve : "vague
  de chaleur" recouvre au moins six définitions, et leurs variantes se
  conçoivent avec la première fiche qui en a besoin. Les épisodes à seuil
  fixe s'écrivent par la grammaire, en noms courts, sans abréviation.
  Cela remplace, le jour même, "l'objet de l'année se mesure sans `x`",
  qui laissait `LF` sans `x` et `HW` avec ou sans.
- La durée minimale d'un épisode est une condition dont l'unité est le
  jour (Lou, 2026-12-08, point 8 des propositions) : `_ge3J`. Elle porte
  sur les épisodes, quand les autres conditions portent sur les valeurs
  de chaque jour, et elle s'écrit après la condition sur les valeurs, à
  cette seule place : `dtTxA_gt30C_ge3J` compte les jours des épisodes
  d'au moins 3 jours au-dessus de 30 °C, `nTxA_gt30C_ge3J` ces épisodes,
  `TxA_gt30C_ge3J` la moyenne des `Tx` de leurs jours,
  `dtTxA_gt(Tx90p_yearday)_ge6J` le `WSDI`. Une seule condition sur les
  valeurs, au plus une durée, et un seuil qui porte un suffixe entre
  parenthèses : la règle se lit sans ambiguïté. Le prototype accepte
  encore l'ordre inverse et refuse la durée sur un agrégat, à corriger.
- La part d'un cumul tombée les jours retenus est une mesure, `c`,
  contribution (Lou, 2026-12-08, point 4 des propositions). C'est le mot
  de ClimPACT (`R95pTOT`, "Contribution from very wet days"), et il se lit
  dans les deux langues. `f` suivi d'une condition reste la part du
  temps : `fRA_gtR95p` est la part des jours, `cRA_gtR95p` la part de la
  pluie. Le `PFL90` de DRIAS, qui le nomme "Fraction", est `cRA_gtR90pA`,
  le dénominateur étant la pluie de tous les jours de la période. `c`
  demande une condition, et vaut pour ce qui se cumule ou s'écoule
  (`cQA_gtQ90p`, la part du volume écoulé pendant les hautes eaux), pas
  pour une température. Le dénominateur de l'ETCCDI, probablement les
  seuls jours humides, est à vérifier avant d'en faire une notation.
- La moyenne par jour d'une grandeur qui se cumule est une mesure, `i`,
  intensité (Lou, 2026-12-08, points 5 et 6 des propositions) : le cumul
  divisé par le nombre de jours retenus. `iRA` est le `PAV` de DRIAS, en
  mm/j, `iRA_ge1mm` son `PINT` et le `SDII` de l'ETCCDI ("simple daily
  intensity index"). Refusée sur une grandeur qui se moyenne sur le pas
  de temps (`iQA` est `QA`). Les intermédiaires `RA-mean`, `RSA-mean_DJF`
  … et `ET0A`, que lisent `epsilon_R`, `epsilon_R_season`, `RAT_R` et
  `RAT_ET0`, deviennent `iRA`, `iRS_DJF` … et `iETPA`, sans changer de
  valeur. Les fondre dans `RA` et `ETPA`, recommandé le 2026-12-06,
  aurait changé le calcul : un cumul (`nansum_strict`) additionne les
  jours présents, et une année à 3 % de lacunes perdrait jusqu'à 3 % de
  son cumul, que l'élasticité lirait comme une variation. Cela remplace
  le point 5 des "autres points" de la proposition.
- Les étiages à seuil fixe s'écrivent par la grammaire (Lou,
  2026-12-08, point 7 des propositions) : `startxQA_ltQ30p`,
  `dtxQA_ltQ30p`, `nQA_ltQ30p`, `dtQA_ltQ30p`. `LF` abrège une condition
  précise, la moyenne glissante sous le plus grand de ses minimums
  annuels, et un seuil fixe n'y entre pas. Ces noms sont courts et ne
  passent pas le test d'une abréviation. La classification les réunit
  aux `LF`, pas le nom.
- L'amplitude thermique du jour, `Tx − Tn`, est une grandeur dérivée du
  registre, `Tr`, comme le `DTR` de l'ETCCDI ("daily temperature range")
  (Lou, 2026-12-08, point 9 des propositions) : `TrA` (le `TRAV` de
  DRIAS), `TrM` (le `DTR`). DRIAS emploie `TR` à la fois pour les nuits
  tropicales et dans `TRAV`, mais `Tr` est une grandeur et non un code.
  `Ta` se lirait `T` suivi de `A`. En réserve, avec `GS`, aucune fiche
  n'ayant `Tx` ni `Tn`.
- L'écriture, point 10 des propositions (Lou, 2026-12-08). Le `J` de
  `TnJ` et `TxJ` reste : `n` dit quelle valeur du jour, `J` une valeur
  par jour, et `TnJXA` se lit comme `QJXA`. L'ordre des morceaux d'un nom
  est fixé : préfixe, mesure et son `x`, cœur, variante, période de
  retour, conditions (la valeur puis la durée), rôle, fenêtre ou
  découpage (`median-txLF-Q10JNA_winter`, `dtTxS_gt30C_ge3J_JJA`).
  L'élasticité et le test de robustesse prennent la grandeur de
  référence en variante, comme l'indice de ε_R : `epsilon_R` devient
  `epsilon-R`, `epsilon_T` `epsilon-T`, `RAT_R` `RAT-R`, `RAT_T`
  `RAT-T`, `RAT_ET0` `RAT-ETP`. Les autres noms d'indices restent
  (`KGE`, `NSE` et leurs voisins, `Bias`, `STD_ratio`, `QR_ratio`, `CR`,
  `a-FDC`, `FDC_p`, `FDC_Q`), lus en entier par le registre. Vérifié le
  même jour sur les fonctions (`src/card/functions/`) : chaque indice a
  une définition et une seule dans le corpus. Trois sont exposés à des
  variantes publiées, sans rien à changer aujourd'hui :
  - `KGE` est celui de Gupta et al. (2009). Le code a déjà le `KGE'` de
    Kling et al. (2012), le rapport des coefficients de variation
    (`KGE(method=2)`), et la littérature un `KGE''` (Tang et al., 2021).
    Le jour où l'un entre, aucun n'est le membre par défaut, et la
    variante s'écrit en lettres, un nombre après le tiret étant une
    période de retour (`KGE-2012` se lirait "de retour 2012 ans").
  - `epsilon-R` est l'estimateur non paramétrique de Sankarasubramanian
    et al. (2001). Un autre estimateur demanderait une seconde variante,
    que la grammaire n'a pas : coller alors la grandeur (`epsilonR`), ou
    permettre deux variantes.
  - `a-FDC` prend la pente entre 33 et 66 % sur les logarithmes décimaux
    (sa description le dit). D'autres bornes et le logarithme népérien
    existent probablement dans la littérature, non vérifié.
- `KGE` prend sa variante dès maintenant (Lou, 2026-12-08) : `KGE-Gupta`
  et `KGEsqrt-Gupta`, la seconde définition étant déjà dans le code. Les
  définitions sont vérifiées le même jour sur la documentation de
  hydroGOF, qui donne formules et références : celle de Gupta et al.
  (2009, Journal of Hydrology 377, 80-91,
  https://doi.org/10.1016/j.jhydrol.2009.08.003), r, α le rapport des
  écarts-types, β le rapport des moyennes, version par défaut de
  hydroGOF, est exactement `KGE(method=1)` ; celle de Kling et al.
  (2012, Journal of Hydrology 424, 264-277,
  https://doi.org/10.1016/j.jhydrol.2012.01.011), γ le rapport des
  coefficients de variation à la place de α, est `KGE(method=2)`
  (`src/card/functions/performance.py`). Elle s'appellerait `KGE-Kling`.
  Celle de Tang et al. (2021) est lue dans l'article le même jour
  (Journal of Climate 34(16), 6493-6511,
  https://doi.org/10.1175/JCLI-D-21-0067.1, section 3d, équation 5) :
  KGE'' = 1 − √((r − 1)² + (α − 1)² + β²), α le rapport des écarts-types
  comme en 2009, et β = (μsim − μobs)/σobs, un écart des moyennes rapporté
  à l'écart-type observé, qui vaut 0 et non 1 quand il est parfait. La
  raison donnée : éviter les valeurs aberrantes quand la moyenne observée
  est proche de zéro (stations sèches, températures proches de 0 °C).
  hydroGOF le décrit juste dans son texte, et faux dans sa formule
  commune, qui garde (β − 1)². card ne la calcule pas, et elle
  s'appellerait `KGE-Tang`. Les variantes s'écrivent en lettres, un
  nombre après le tiret étant une période de retour. `STD_ratio` reste le
  α de `KGE-Gupta`.
- Le registre (Lou, 2026-12-08, point 11 des propositions). Le
  vocabulaire de la grammaire est un fichier de données,
  `src/card/nomenclature.yaml`, que lisent l'analyseur et le linter. Il
  fait la paire avec `dev/nomenclature.md`, la règle écrite pour les
  personnes d'un côté, son vocabulaire lisible par une machine de
  l'autre. `topics.yaml` classe les variables, `nomenclature.yaml` les
  nomme, `alignments.yaml` les relie aux autres référentiels. Chaque
  jeton y a son sens en français et en anglais. Ses sections : les
  grandeurs, les pas de temps, les statistiques, les mesures, les
  préfixes, les conditions, les abréviations avec leur forme développée
  (`LF`), les objets que la grammaire n'écrit pas (`Flood`, `GS` en
  réserve), les fenêtres (leurs dates, et le but d'une fenêtre
  hydrologique), les éclatements, les rôles, les variantes, les indices
  et les paramètres. Restent dehors les phrases des fiches, les codes des
  autres référentiels, la notation d'affichage (point 13) et la
  correspondance des anciens noms (`dev/renaming.md`).
  - Une grandeur dit ce qu'elle est, une mesure ce qu'elle exige. La
    grandeur porte son unité, une seule fois, son intégration sur un pas
    de temps (somme ou moyenne), sa grandeur mère si elle est partielle
    (`Rl` dans `R`), si elle s'écoule, et sa formule si elle est dérivée
    (`Tr`, `Qr`). La mesure dit ce qu'elle demande : `i` une grandeur qui
    se somme, `v` une grandeur qui s'écoule, `c` l'une ou l'autre et une
    condition. Le linter vérifie l'accord. La liste des mesures permises
    par grandeur, proposée d'abord, obligeait à repasser sur chaque
    grandeur à chaque mesure nouvelle.
  - Une variante est une méthode (`BFJ-Wal`, `KGE-Gupta`), une grandeur
    (`epsilon-R`, `RAT-ETP`) ou un nom de variable (`startxLF-Q10JNA`).
    Chaque entrée qui prend une variante dit de quelle sorte, et les
    méthodes ont leur section, avec leur libellé et leur référence.
  - `inputs.yaml` s'y fond, et le registre ne tient aucune liste
    d'entrées, être une entrée étant un rôle (`dev/decisions.md`, "Le
    thésaurus a ses propres adresses"). Les grandeurs portent l'unité,
    les séries de base (`QJ`, `RJ`, `RlJ`, `RsJ`, `TJ`, `ETPJ`) leurs
    libellés écrits à la main, les rôles (`obs`, `sim`, `lim`) les leurs,
    les paramètres (`S` et les six dates de période) leur libellé et leur
    type. Pour le calcul, `inputs.yaml` ne sert qu'à marquer les dates,
    que l'extraction confie à stase comme paramètres (`_date_param_cols`,
    `src/card/extraction.py`). Les données se relient aux fiches par le
    nom de colonne, sans lui. Le moteur garde la marque des dates, la
    liaison par nom, `rename=`, les suffixes et les entrées facultatives,
    et rien ne change dans stase.
  - Une fiche ne prend que des séries de base, avec un rôle au besoin, et
    des paramètres : elle décrit toute sa procédure (`dev/decisions.md`).
    C'est déjà le cas des 226 fiches, mesuré le 2026-12-08, et le linter
    le garde.
  - Le thésaurus n'y perd rien. `input/Q` devient `variable/QJ`, comme
    prévu (`dev/plans/2026-12-06_stable-identifiers.md`). `Q_obs` et
    `Q_sim` sont des places et non des concepts. La section `inputs`
    d'`alignments.yaml` se range par grandeur pour ce qui vaut pour elle
    (I-ADOPT, CF, la phase de `Rl` et `Rs`), par série de base pour ce
    qui ne vaut que pour la série (le "1 day mean river discharge" de
    Theia, les codes du SCHAPI).
- **Complété le 2026-12-08** : le retrait n'attend pas le partage des
  étapes (plus bas).
  Les fiches qui regroupent des variables distinctes disparaissent (Lou,
  2026-12-08, point 12 des propositions) : `allLF`, `allLF_summer`,
  `allLF_winter`, `median-allLF`, `delta-allLF_H`,
  `delta-allLF_summer_H`, `delta-allLF_winter_H`, `RA_all` et
  `RA_ratio`. Elles existaient pour calculer une seule fois les étapes
  communes de leurs variables, et elles faisaient sortir 28 variables de
  deux fiches, ce qui a déjà donné deux libellés à une variable, deux
  classements à `RAs` et deux variables publiées comme des dates
  (`_check_libelles_partages`, `src/card/schema.py`). Mesuré le
  2026-12-08 sur les données de test : `allLF` prend 1,4 s, ses cinq
  fiches 4,1 s, aux valeurs identiques, et 1,7 s quand l'extraction
  calcule une fois les étapes identiques des fiches demandées ensemble
  (prototype jetable). Ce partage vient d'abord, comme une étape à part
  entière (`ROADMAP.md`, "Ne rien calculer deux fois"). Douze fiches sont
  créées, pour les variables qui n'existaient que dans un regroupement :
  les dix `delta-` saisonniers des caractéristiques d'étiage, `fRl` et
  `fRs`. Le linter refusera qu'une variable sorte de deux fiches, ce qui
  remplace la vérification croisée des libellés. L'identifiant d'une
  fiche est le nom de ce qu'elle produit, suivi de `_H` pour une fiche à
  horizon : sa variable, son éclatement (`QM_month`), son objet (`FDC`),
  ou sa variable principale quand son test l'accompagne (`alpha-QA` et
  `hyp-alpha-QA`). Réunir des variables revient à la classification. Le
  retrait se fait avec le renommage, qui change déjà tous les noms, et
  rien n'est encore publié.
- Le nom d'une variable et sa notation d'affichage (Lou, 2026-12-08,
  point 13 des propositions).
  - Le nom s'écrit une fois, dans `meta.global.variable`, à côté de
    `input_vars` : la signature de la procédure, ce qu'elle prend et ce
    qu'elle donne, neutre et non traduite. Il quitte `meta.en` et
    `meta.fr`. Il reste déclaré et ne se déduit pas du `process`, pour
    trois raisons qui appliquent la doctrine du `method`
    (`dev/plans/2026-08-03_method-field.md`, "Deux fan-out" et
    "Décisions prises, à ne pas rouvrir"). Il énumère les sorties d'un
    éclatement, que le `process` n'écrit pas (`QMA` et `compress`
    donnent `QMA_jan` … `QMA_dec`). Il fixe l'ordre des listes par
    variable (`name`, `unit`, `description`, `is_date`, `relative`,
    `palette`), qui suivraient sinon l'ordre de stase. Et le confronter
    aux colonnes produites est un contrôle (`tests/test_method.py`). Le
    supprimer, proposé par Claude puis retiré le même jour, aurait défait
    ces trois rôles. L'`id` nomme la fiche et non ses sorties : mesuré le
    2026-12-08, il est le nom de l'unique sortie dans 126 fiches, ce nom
    suivi de `_H` dans 54, et 46 fiches ont plusieurs sorties.
  - Le nom français disparaît comme nom. Mesuré le 2026-12-08, 265
    variables sur 472, dans 106 fiches, en avaient un différent : une
    seconde nomenclature traduite (`moyenne-QA`, `debutBE`, `dtCrue`,
    `CDC_p`, `QMNA_été`, `QMA_janv`), qui avait déjà divergé
    (`nVCN10-5` pour `n-VCN10-5`). Il ne nommait aucune colonne et ne
    servait qu'à l'affichage et à la recherche.
  - La notation d'affichage s'appelle `alt_variable`, qui se lit à côté
    de `variable` et que le thésaurus publie en `skos:altLabel`, le
    libellé alternatif de SKOS. Elle s'écrit dans `meta.en` et `meta.fr`,
    comme `name` et `unit`, et un code qui vaut dans les deux langues s'y
    écrit deux fois (`VCN10`, `BFI`, `Q90`) : chaque bloc dit seul ce
    qu'il affiche, sans ordre de lecture à connaître. Une place de plus
    dans `meta.global`, proposée d'abord, n'épargnait qu'une ligne pour
    une règle de plus (Lou, 2026-12-08). Un usage propre à une langue y
    trouve sa place (`CDC` et `FDC`, `dtCrue` et `dtFlood`, `VCN10 été`
    et `VCN10 summer`). Rien n'est obligatoire, et le nom s'affiche en
    l'absence de notation. Une valeur pour une sortie, une liste alignée
    sur `variable` pour plusieurs, comme `name`. Ce n'est jamais un
    identifiant, et espaces et accents y sont permis. Le linter refuse
    une valeur égale au nom d'une autre variable, qui referait le faux
    ami `QJ`, ou au nom de sa propre variable, qui ne dirait rien de
    plus.
  - La table de métadonnées en sortie porte une colonne `variable` au
    lieu de `variable_en` et `variable_fr`, comme les autres champs
    neutres (`is_date`, `relative`), et `alt_variable_en`,
    `alt_variable_fr` déjà résolues. `card.list_cards` cherche dans
    `alt_variable`, le catalogue et la figure l'affichent. Hors de card,
    cela touche une lecture de `variable_en` dans card-api et un test de
    card4r, dans la version du renommage.
  - Les noms français d'aujourd'hui ne sont pas recopiés. Une famille
    reçoit une forme française là où elle sert, d'après le besoin
    d'Explore2 (Lou) : les saisons (`été`, `hiver`), la crue (`Crue`), la
    courbe des débits classés (`CDC`), sans doute les caractéristiques
    d'étiage, et pas `QB`. La liste est présentée à Lou en une passe à
    l'application.
  - Dans le YAML, `meta.global` vient juste sous `id`, avant `meta.en` et
    `meta.fr` : la signature se lit d'abord (Lou, 2026-12-08). Aucun code
    ne dépend de l'ordre des blocs, vérifié le même jour : le loader lit
    `meta` par clé, et aucun script ne réécrit les fiches.
- La version des fiches au renommage (Claude, 2026-12-08, laissé à son
  jugement par Lou). Une fiche dont le nom d'une sortie change passe à
  la version majeure, même à valeurs identiques : c'est le précédent de
  `median-QJ` devenu `QJD`, de 1.1.1 à 2.0 (`dev/renaming.md`), et la
  règle des versions de fiche, majeure quand les sorties changent. Une
  fiche dont seuls l'entrée (`Q` devenu `QJ`) et les intermédiaires
  changent de nom passe à la version mineure : son `method` change, ses
  sorties non. Le paquet coupe une version le jour où le renommage est
  livré, comme toute rupture de sorties (`CHANGELOG.md`, "Versions, en
  cinq phrases").
- L'ordre de l'application (Lou, 2026-12-08, après l'état des lieux du
  soir). Les regroupements se retirent avec le renommage, sans attendre
  que l'extraction calcule une seule fois les étapes communes : ce
  partage vient après, et c'est l'étape qui inquiète le plus Lou, pas un
  préalable. L'application se fait sur une branche, fusionnée quand
  card-api et card4r sont prêts. Suivi :
  `dev/plans/2026-12-08_nomenclature-application.md`.

- Trois règles proposées par Claude en relisant la norme révisée,
  acceptées par Lou le 2026-12-08 au soir
  (`dev/plans/2026-12-08_nomenclature-application.md`, "Doutes") : une
  période de retour vaut au moins 2 ans, la valeur de période 1 étant
  atteinte chaque année ; la durée minimale d'un épisode ne s'écrit
  qu'avec `_ge`, une durée "minimale", `_gt3J` étant une seconde écriture
  de `_ge4J` ; le zéro d'un seuil s'écrit avec l'unité de seuil de la
  grandeur quand elle en a une (`_gt0mm`, `_lt0C`), nu pour le débit
  (`fQ_le0`), pour qu'il n'ait qu'une écriture. Restent en attente de
  Lou : la variante de `LF` limitée aux minimums journaliers ou glissants
  (`QMNA` refusé), et le nom de l'indice `BFM`, qui se lit aussi comme le
  débit de base mensuel.

## Proposé en autonomie le 2026-12-08, relu par Lou (points 1 à 13)

Lou a laissé Claude avancer seul le 2026-12-08, en gardant les doutes
pour la fin. Ce qui suit n'est pas décidé : chaque point dit d'où il
vient et ce qui le fonde, avec une confiance, pour être relu et défait un
à un si besoin. La recherche est dans
`dev/plans/2026-12-07_grammar-review.md`, sections "Les 27 indices" et
"DRIAS, lu en entier".

1. **La forme longue partout** (dit par Lou le 2026-12-08, à confirmer).
   Une part ou un nombre de jours écrit toujours sa condition, opérateur
   compris : `fQ01A` devient `fQA_gtQ01` (la fonction compte `q > lim`,
   `src/card/functions/fdc.py`), de même `fQA_gtQ05`, `fQA_gtQ10`.
   `dtQ10A`, proposé le 2026-12-06, devient `dtQA_gtQ10`. La forme courte
   cachait l'opérateur, et deux écritures d'un même calcul sont
   refusées. `fQ01A` peut rester la notation d'affichage. Si Lou le
   confirme, cela remplace "inchangé" pour `fQ01A` dans les décisions du
   2026-12-06 et 07, et l'écriture `fTx90pA` du faux ami des centiles,
   qui devient `fTxA_gtTx90p`. Confiance élevée. **Tranché par Lou le
   2026-12-08, et élargi** à `VCN10`, à `BFI` et au sens des quantiles
   ("Ce qui est décidé").
2. **Le seuil d'une condition, quand ce n'est pas une valeur, est le nom
   d'une variable de la même grandeur** : `_ltQ90`, `_gtTx90p`,
   `_gtR95p`. Le 2026-12-07, le débit écrivait sa grandeur (`_ltQ90`) et
   les centiles non (`_gt90p`) : une même notion, deux écritures. Le
   seuil suit alors la grammaire des quantiles, son grain compris : sans
   lettre, sur la chronique ou sur la période de référence donnée à
   l'exécution (`dtRA_gtR99p`, le `RRR99` de DRIAS), avec `A`, sur
   l'année même (`cRA_gtR90pA`, le `PFL90`). Le nom s'allonge
   (`fTxA_gtTx90p`, 12 caractères). Cela remplace le seuil sans grandeur
   (`_gt90p`) des 27 indices de la prise de recul. Confiance moyenne.
   **Tranché par Lou le 2026-12-08** ("Ce qui est décidé"), avec `p`
   partout (`_gtQ99p`).
3. **La population d'un centile ne se tait pas** (Lou, 2026-12-08, "aucune
   règle tacite"). Sans autre mention, un centile se prend sur tous les
   jours de la série, comme chez DRIAS. Une condition qui suit le centile
   restreint les jours qui y entrent, comme pour un cumul : `R95p_ge1mm`
   est le centile 95 des seuls jours d'au moins 1 mm, celui de l'ETCCDI.
   `Tx90p_yearday` est le centile de chaque jour calendaire. Ces deux-là
   n'ont pas d'écriture comme seuil d'une condition, faute d'une fiche
   qui en ait besoin. Ce qui sépare une définition d'une procédure se
   lit chez les sources mêmes. Ce qu'elles traitent comme une option d'un
   même indice, ou ce qui ne change que les bords de la période, reste
   de la procédure, écrit à côté de la notation : une suite sèche qui
   passe d'une année à l'autre est une option de climdex.pcic
   (`spells.can.span.years`), et le cumul sur cinq jours, finissant à
   l'ETCCDI et centré chez card, ne diffère qu'aux bords. Ce qu'elles
   nomment autrement est une définition : xclim a dû nommer
   `days_over_precip_doy_thresh` le centile du jour calendaire, et DRIAS
   et l'ETCCDI ne prennent pas leurs centiles sur les mêmes jours. Un
   indice de l'ETCCDI à centile n'est donc pas une notation d'une
   variable de card qui prend le sien autrement, une note de portée peut
   dire l'écart. Confiance élevée sur la règle, la forme est réservée.
   À reprendre avec lui : les seuils composés, qui portent un préfixe ou
   un suffixe (`mean-QA`, `QMNA-5`, `Tx90p_yearday`, `R95p_ge1mm`),
   relevés le 2026-12-08 ("Ce qui est décidé", le seuil d'une condition).
   **Tranché par Lou le 2026-12-08** pour la règle ("Ce qui est
   décidé"), et les seuils composés s'écrivent entre parenthèses.
4. **La mesure `c`, contribution au cumul** : la part du cumul de la
   période tombée les jours retenus. `cRA_gtR95p`, et le `PFL90` de
   DRIAS, `cRA_gtR90pA`. `f` ne convient pas, une condition après lui
   donnant la part du temps. La condition de Lou ("si Météo-France
   calcule ou nomme à peu près ainsi") est remplie par le calcul : DRIAS
   calcule `PFL90` ainsi (la pluie des jours au-dessus du centile 90 de
   l'année, sur la pluie de tous les jours) et le nomme "Fraction". Le
   tableau de ClimPACT appelle "Contribution from very wet days" son
   `R95pTOT`, dont la formule n'a pas été lue : il est probable qu'il
   divise par la pluie des seuls jours humides, à vérifier avant d'en
   faire une notation. Confiance élevée sur le besoin d'un jeton, moyenne
   sur la lettre. **Tranché par Lou le 2026-12-08** ("Ce qui est
   décidé"), étendu aux débits.
5. **La mesure `i`, intensité** : la moyenne par jour d'une grandeur qui
   se cumule, cumul divisé par le nombre de jours retenus. `iRA` est le
   `PAV` de DRIAS (en mm/jour), `iRA_ge1mm` son `PINT` et le `SDII` de
   l'ETCCDI ("simple daily intensity index"). Refusée sur une grandeur
   qui s'intègre par moyenne, `iQA` étant `QA`. Confiance moyenne.
   **Tranché par Lou le 2026-12-08** ("Ce qui est décidé").
6. **Le point 5 en découle autrement que recommandé.** `RA-mean`,
   `RSA-mean` et `ET0A` sont des moyennes annuelles ou saisonnières
   d'une grandeur qui se cumule : `iRA`, `iRS`, `iETPA`, sans changer de
   valeur. Les fusionner dans `RA` et `ETPA` aurait changé le calcul dans
   le mauvais sens : `nansum_strict` compte un jour manquant comme un
   zéro, et une année à 3 % de lacunes perdrait jusqu'à 3 % de son cumul,
   un écart que l'élasticité et le test de robustesse lisent comme une
   variation. La moyenne n'a pas ce biais. Confiance moyenne.
   **Tranché par Lou le 2026-12-08** ("Ce qui est décidé").
7. **Le point 2 de la prise de recul, les étiages à seuil fixe** : la
   forme grammaticale, `startxQA_ltQ70`. Le nom ne classe pas (point 1),
   et un registre ne nomme que ce que la grammaire ne sait pas écrire :
   `startLF-Q70` est donc refusé. `LF` garde le seul seuil que la
   grammaire n'écrit pas, le maximum des `VCN10`. Confiance élevée, la
   conséquence de deux règles décidées.
   **Tranché par Lou le 2026-12-08** ("Ce qui est décidé"), avec `p`
   partout (`startxQA_ltQ30p`).
8. **Les jours pris dans des épisodes d'une longueur minimale** (notion 6,
   `WSDI`, `CSDI`) : une condition en jours sur la longueur de l'épisode,
   `_ge6J`, le `J` des fenêtres glissantes (`R5J`). `dtTxA_gtTx90p_ge6J`
   est le `WSDI` au centile près (point 3). Une condition dont l'unité
   est le jour porte sur l'épisode, les autres sur les valeurs
   journalières : c'est une exception à la règle du grain du 2026-12-08
   ("une condition porte toujours sur les valeurs journalières"), à
   écrire comme telle si elle est retenue. Réservé, aucune fiche.
   Confiance faible. **Tranché par Lou le 2026-12-08** ("Ce qui est
   décidé").
9. **L'amplitude thermique du jour**, `Tx − Tn`, est une grandeur à
   déclarer, `Tr` (le `TR` de `TRAV` chez DRIAS) : `TrA`, `TrM` (le `DTR`
   de l'ETCCDI). La saison de croissance (`GSL`) est un épisode du
   registre, `GS`, et sa durée `dtGS`. Réservés. Confiance faible sur les
   lettres. `GS` est mis en réserve le 2026-12-08 ("Ce qui est décidé",
   l'abréviation et la sélection). `Tr` **tranché par Lou le
   2026-12-08** ("Ce qui est décidé").
10. **Le reste du point 6 de la prise de recul.** Le `J` de `TnJ` et
    `TxJ` reste, chaque série de base portant son pas de temps (`QJ`,
    `TJ`) et `TnJXA` se lisant comme `QJXA`. `Flood` est réglé depuis le
    2026-12-07 ("Ce qui est décidé"). Les séparateurs dans les noms
    d'indices (`a-FDC`, `epsilon_R`, `STD_ratio`) restent : un nom du
    registre se lit entier avant la grammaire, et la règle 5 de "Ce
    qu'une machine vérifie" interdit qu'il s'y lise. Les empilements
    suivent l'ordre des suffixes (`median-tLF-VCN10_winter`). Confiance
    moyenne.
    **Tranché par Lou le 2026-12-08** ("Ce qui est décidé"), avec
    `epsilon-R` et `RAT-R`.
11. **Le point 10, le registre** : un fichier à côté de `topics.yaml`,
    `src/card/registry.yaml`, lu par l'analyseur et par le linter. Ses
    sections : les grandeurs (libellés, unité, intégration par somme ou
    moyenne, sens des quantiles, mesures permises), les pas de temps, les
    statistiques, les mesures, les préfixes, les épisodes (`LF`,
    `Flood`), les fenêtres nommées (dates et but), les éclatements, les
    rôles, et les indices avec leurs exceptions écrites (`BFI`).
    `inputs.yaml` s'y fond : une entrée devient une grandeur et une place.
    Confiance élevée sur le principe, le nom du fichier est à choisir.
    À relire avec les décisions du 2026-12-08 : le sens des quantiles
    sort des grandeurs (`p` partout), `BFI` n'est plus une exception, et
    le registre porte en plus les abréviations avec leur forme
    développée (`LF`), les objets que la grammaire n'écrit pas (`Flood`,
    `GS`), les mesures `n`, `c`, `i`, et la grandeur dérivée `Tr`.
    **Tranché par Lou le 2026-12-08** ("Ce qui est décidé"), sous le nom
    `nomenclature.yaml` et sans liste d'entrées.
12. **Une question, sans proposition ferme : les identifiants des fiches
    à plusieurs variables** (`dev/audits/2026-12-08_names-and-computations.md`).
    `allLF`, `RA_all` et `RA_ratio` n'ont pas de règle, et `all` change
    de place d'une famille à l'autre. Pour l'épisode, `all` à la place de
    la mesure se lit bien : `allLF-VCN10`, `median-allLF-VCN10`,
    `delta-allLF-VCN10_H`, `allLF-VCN10_summer`. Pour `RA_all` (`RA`,
    `RlA`, `RsA`, qui ont chacun leur fiche) et `RA_ratio` (`fRl`, `fRs`),
    deux voies : les garder sous une règle à écrire, ou retirer `RA_all`
    et faire de `RA_ratio` deux fiches. Le retrait touche ceux qui
    appellent ces fiches par leur nom, card-api compris. Les dix variables
    de `delta-allLF_summer_H` et `delta-allLF_winter_H` n'existent dans
    aucune autre fiche : retirer ces deux-là demanderait les dix fiches
    saisonnières que `ROADMAP.md` liste sous "Complétion de symétrie".
    `FDC` produit deux colonnes, mais d'un même objet, et garde son nom
    (`dev/nomenclature.md`, §9, point 7). Les exemples sont à relire avec
    les noms du 2026-12-08 : les mesures de `LF` prennent `x` et la
    variante `-Q10JNA` (`startxLF-Q10JNA`).
    **Tranché par Lou le 2026-12-08** ("Ce qui est décidé") : les
    regroupements disparaissent, une fois que l'extraction calcule une
    seule fois les étapes communes.
13. **La notation d'affichage** (forme à concevoir, décision du
    2026-12-08) : un champ `display` de `meta.global`, une valeur par
    variable comme `variable`, facultatif, le nom tenant lieu de notation
    en son absence. Court et assumé moins précis, il peut être partagé
    (`startLF` pour `startLF-VCN10` et `startLF-VCN3`) et n'est jamais un
    identifiant. Le linter refuse une notation d'affichage qui est le nom
    d'une autre variable du corpus : `QJ` pour le régime moyen
    reconstruirait le faux ami que la nomenclature défait. Confiance
    moyenne. Trois choses à y ajouter, relevées le 2026-12-08 :
    - les codes devenus notations d'affichage ce jour-là (`VCN10`,
      `Q90`, `BFI`, `fQ01A`), et ceux du climat (`FD` pour
      `dtTnA_lt0C`)
    - une notation d'affichage se cherche : qui tape `FD` doit trouver
      `dtTnA_lt0C` (`card.list_cards` cherche aujourd'hui dans
      `variable_en` et `variable_fr`, `src/card/management.py`)
    - 89 fiches ont déjà un nom de variable français différent de
      l'anglais, dans `meta.fr.variable` (`debutBE` pour `startLF`, `QB`
      pour `BF`, `CDC_p` pour `FDC_p`, `moyenne-QA`, `Biais`,
      `KGEracine`, `QMA_janv`). Il s'affiche dans le catalogue et se
      cherche, une notation d'affichage française en pratique, que
      l'inventaire de la nomenclature n'a pas lue (il ne lit que
      `variable_en`). Décider ce qu'il devient : une notation d'affichage
      par langue, ou le même nom dans les deux langues.
    **Tranché par Lou le 2026-12-08** ("Ce qui est décidé"), sous le nom
    `alt_variable`, et `variable` passe dans `meta.global`. Mesuré le
    même jour, ce sont 106 fiches et non 89.

## Ce que les règles doivent prévoir

Voir large, pour ne plus y revenir.

- **Les autres pas de temps** : `I` (instantané, déjà réservé), l'heure
  (pas de lettre aujourd'hui), et ce que devient le journalier implicite
  de `QA`, `QMNA` ou `VCN10`. La position 2 dit le pas de temps sur
  lequel on prend l'extrême : `QJXA` et `QIXA` diffèrent, `QMNA` reste
  `QMNA` quelle que soit la série de base.
- **Les autres grandeurs** : `R` (et `Rl`, `Rs`), `T`, `ETP`, `BF`, et
  leurs séries de base. `RJ`, `TJ` et `ETPJ` ne sont pas des variables du
  corpus (vérifié le 2026-12-06).
- **Les régimes** de toutes les grandeurs : moyens, médians, lissés,
  journaliers, mensuels, saisonniers.
- **Les séries éclatées** par mois ou par saison (`QMA_month`, `_season`)
  et les préfixes inter-annuels (`mean-`, `median-`, `delta-`, `alpha-`,
  `n-`).
- **Les colonnes intermédiaires** des fiches. `QMNA-5` passe par `QMA`
  puis `QMNA`, et `QMA` y est la série mensuelle que la grammaire nomme
  `QM`. Dans une famille unique, un intermédiaire qui est une variable du
  corpus porte son nom.
- **Les noms de place**, rôles et paramètres : `Q_obs`, `Q_sim`, `Q_lim`,
  `ET0_obs`.
- **Les ensembles** : rien à nommer. Les 25 membres de FYRE se livrent
  ensemble, sans agrégation entre membres (Jean-Philippe Vidal, rapporté
  par Lou le 2026-12-07). Un membre est une chronique, comme celle d'une
  station, et n'entre pas dans le nom d'une variable.
- **Les sigles internationaux** gardés tels quels (ETCCDI).

## La méthode

1. [x] **Un inventaire mécanique** : chaque variable et chaque colonne
   intermédiaire du corpus, lue dans la grammaire, avec ses collisions et
   ses exceptions. Fait le 2026-12-06 :
   `dev/audits/2026-12-06_nomenclature.md`.
2. [ ] **Les règles proposées**, peu nombreuses et écrites pour durer,
   avec pour chaque cas litigieux deux ou trois options et une
   recommandation. Proposées le 2026-12-06 (section suivante),
   validation par Lou.
3. [ ] **La table de renommage** qui en découle, présentée en entier, avec
   un niveau de confiance par ligne. Validation par Lou. Écrite le
   2026-12-08 par familles ("La table de renommage"), membres compris
   par `scripts/nomenclature/trial.py --table`.
4. [ ] **L'application par un script** : fiches, `inputs.yaml`, tests,
   README. Le script monte les versions des fiches. La vérification porte
   sur les valeurs : une sortie renommée garde ses valeurs, ce que
   mesurent les résultats de référence des tests.
5. [ ] **`dev/nomenclature.md` révisé**, et `dev/renaming.md` reçoit la
   table telle quelle, sans plus.
6. [ ] **Une version publiée le jour même**, puisque des noms de sortie
   changent, et un message à card-api, à card4r et au lab.

Faire simple : le but est que ce qui est calculé soit juste et testé,
pas que chaque étape interne soit retraçable (Lou, 2026-12-06).

## La proposition (étape 2)

> Écrite le 2026-12-06 et gardée pour la trace du raisonnement. Une
> bonne part en est dépassée (`VC`, les débits classés sans `p`, `BFI`,
> `fQ01A`) : "Ce qui est décidé" fait foi.

Lou a demandé le 2026-12-06 un système lisible par un humain et fiable
pour une machine, éprouvé en nommant bien plus que le corpus, et a
autorisé tout changement justifié. Le lien avec les anciens noms vient
après.

### Ce qu'un nom doit tenir

1. **Un nom, un calcul.** Le même nom désigne le même calcul partout :
   sortie d'une fiche, colonne intermédiaire, donnée venue d'ailleurs.
   C'est ce qui permettra de repartir d'une variable intermédiaire. La
   procédure reste hors du nom : le début de l'année hydrologique, la
   période, les seuils de lacunes, la formule de l'ETP, la loi ajustée.
   Une fenêtre partielle, un seuil ou une période de retour font partie
   du nom.
2. **Un nom se lit par une grammaire et des registres.** Chaque jeton a
   une entrée dans un registre lisible par une machine, avec son sens en
   français et en anglais. Un analyseur décompose le nom en facettes, et
   le linter refuse un nom qu'il ne lit pas, un synonyme, ou un nom qui
   contredit le calcul.
3. **Les sigles qui ont cours restent.** `QA`, `QMNA`, `QJXA`, `VCN10`,
   `VCX3`, `tVCN10`, `QMNA-5` sont ceux du Sandre et du SCHAPI, et la
   grammaire les produit tels quels.
4. **Une seule écriture par calcul.** Quand deux écritures seraient
   possibles, la grammaire en interdit une et dit laquelle employer.

### La forme d'un nom

```
préfixe  soudé  cœur  variante  retour  condition  rôle  fenêtre ou éclatement
                QMNA            -5
delta-          QMNA                                     _summer
         t      QJXA
mean-           QJ                                       _yearday
         dt     RJ                      _ge20mm          _month
                BFJ   -LH
                QJ                                 _obs
```

Le cœur dit ce qui se passe dans l'année, les préfixes ce qui se calcule
sur toute la chronique, les suffixes précisent. On lit de gauche à
droite, de l'extérieur vers l'intérieur, comme aujourd'hui.

### Le cœur : la variate d'Oberlin

- **La grandeur**, d'un registre fermé : `Q`, `BF`, `Qr` (débit rapide),
  `R`, `Rl`, `Rs`, `T`, `Tn`, `Tx`, `ETP`. Chaque grandeur dit comment
  elle s'intègre sur un pas de temps, par moyenne (`Q`, `T`) ou par somme
  (`R`, `ETP`) : la règle de la case vide du §4 devient une donnée, que
  le linter confronte au calcul. `Tn` et `Tx`, températures minimale et
  maximale du jour, sont les grandeurs de la météorologie, et elles
  évitent d'empiler deux statistiques (`TnJXA` est le `TNx` de l'ETCCDI).
  Leur indice est en minuscule, comme celui de `Rl` et `Rs` et selon la
  règle d'Oberlin pour les indices, ce qui le sépare du `X` de maximum
  dans `TxJXA`.
- **Le pas de temps**, toujours écrit : `I` instantané, `H` heure, `J`
  jour, `M` mois, `S` saison (qui exige une saison nommée), `A` année. Et
  `nJ` (ou `nH`) pour une fenêtre glissante centrée de n jours ou
  heures, le `kj` d'Oberlin (`R5J`), sauf pour le débit en jours (`VC`,
  plus bas).
- **La statistique et sa saison**, facultatives et toujours ensemble :
  `N` minimum, `X` maximum, suivis de `A` (une valeur par an) ou de `J`
  (une valeur par jour, depuis l'instantané ou l'horaire, comme le `QIXJ`
  du SCHAPI).
- **Les quantiles** forment une famille à part, sur la série journalière
  sous-entendue comme dans les débits classés : un nombre seul pour le
  sens "dépassé" (`Q90`), suivi de `p` pour un centile (`T90p`), selon
  ce que le registre fixe pour la grandeur. Sans lettre, sur toute la
  chronique (`Q90`), avec `A`, année par année (`Q90A`). La médiane est
  le quantile 50 (`Q50`). Le jeton `D` proposé en juillet pour la
  médiane disparaît.
- **La moyenne glissante du débit s'écrit `VC`** : `VC10` est la série,
  `VCN10` et `VCX10` ses extrêmes annuels, la saison `A` sous-entendue.
  `Q10J` est refusé. Pour les autres grandeurs, `nJ` dit la fenêtre
  glissante (`R5J`, `T7J`), comme dans la notation du SCHAPI.

Ce qui en découle pour le corpus :

- la série de base prend son pas de temps : `QJ`, `RJ`, `TJ`, `ETPJ`
- `QNA` devient `QJNA`, comme `QJXA` et le `QJ-N` du SCHAPI
- `QMA_month` devient `QM_month` : sans statistique, la lettre `A`
  n'avait plus que le sens "une valeur par an", que la fenêtre porte
  déjà, et la série mensuelle reprend le nom d'Oberlin. De même
  `QS_season`, `RM_month`, `TS_season`, `ETPM_month`, `QS_JJASO`
- l'indice suit la grandeur : `RlA`, `RsM_month`
- `RC5` devient `R5J`, `RCXA1` devient `RJXA`, `RCXA5` devient `R5JXA`
- les quantiles du débit ne changent pas

### Les préfixes : ce qui se calcule sur toute la chronique

Un préfixe porte sur toutes les valeurs de la série, sur la chronique ou
sur la période. C'est la transcription des fonctions statistiques
d'Oberlin, qui écrit `m(v)` la moyenne d'une variate et `s(v)` son
écart-type (`dev/references/oberlin-1994.md`, sigles statistiques), et
que la norme note déjà en préfixes (§6) : `mean-QA` est son `m(QA)`.

- Réductions : `mean-`, `median-`, `min-`, `max-`, `sd-` (écart-type),
  `cv-` (coefficient de variation).
- Tendance et changement : `alpha-`, `hyp-alpha-`, `delta-`.
- Seuils : `n-`, `rp-`. Un niveau de retour reste un suffixe, `-T`
  (`QMNA-5`).

Une seule réduction par nom, sauf `hyp-alpha-`, et `delta-` ou `n-`
devant un niveau de retour (`delta-QJXA-10`, `n-VCN10-5`). `median-QJ`
est refusé au profit de `Q50` : la médiane des débits journaliers est un
débit classé.

**Les régimes en sortent sans jeton nouveau** : un régime est une
réduction faite pour chaque position dans l'année. `mean-QJ_yearday` est
le régime journalier moyen (aujourd'hui `QJ`), `median-QJ_yearday` le
médian (`QJD`), `mean-QM_month` le régime mensuel (aujourd'hui `QM`),
la moyenne des débits mensuels, comme `mean-RMA_month` pour la pluie.
Un régime des débits classés s'écrit avec le quantile
(`Q90_yearday`), sauf la médiane, qui garde le préfixe de sa famille
(`median-QJ_yearday`, `Q50_yearday` étant refusé).

**Les extrêmes sur toute la chronique aussi** : `min-QJ` est le plus
faible débit journalier de la chronique (le `QJ(Min)` du SCHAPI,
`src/card/alignments.yaml`).

### Les soudés, les épisodes et les seuils

Un soudé (`t`, `start`, `center`, `end`, `dt`, `v`, `f`) mesure un objet
de l'année et donne une valeur par an. Il s'applique à trois choses :

- un cœur à statistique : `tQJXA`, date du maximum annuel
- un quantile, pour compter les jours qui le dépassent : `fQ01A` (part
  des jours au-dessus du `Q01`, inchangé), `dtQ10A` (leur nombre),
  `fTx90pA` (part des jours au-dessus du centile 90 de la température
  maximale, le `TX90p` de l'ETCCDI)
- un épisode du registre : `dtLF`, `startLF`, `dtFlood`, et `dtCDD`, la
  plus longue suite de jours secs (le `CDD` de l'ETCCDI). `t` y est
  refusé, puisqu'il ne dirait pas si c'est le début, le centre ou la fin
- une condition, ce qui est nouveau : `dtRJ_ge20mm`, nombre de jours de
  pluie d'au moins 20 mm (aujourd'hui `dtRA20mm`), `dtQJ_ltlim`, nombre
  de jours sous un seuil fourni, qui n'existe pas encore

Une condition s'écrit `_lt`, `_le`, `_gt` ou `_ge`, suivi d'un nombre et
de son unité (`20mm`, `0C`), de `lim` (un seuil fourni en colonne), ou
d'un quantile de la même série, en dessous seulement (`dtQJ_ltQ90`) :
au-dessus, c'est la forme courte `dtQ10A`.

`dt` mesure toujours une durée : celle d'un épisode, continu par
définition, ou le cumul des jours d'une condition. L'audit relevait deux
sens de `dt`, la forme du nom les sépare.

La part d'une grandeur partielle dans sa grandeur mère s'écrivait par le
suffixe `_ratio` (décidé le 2026-12-07), et `f` restait la fréquence des
jours (`fQ01A`). La question est rouverte le même jour, avec toute la
zone de `f`, `dt`, `v` et `_ratio` : la proposition qui en sort est dans
`dev/plans/2026-12-07_grammar-review.md`.

### Les suffixes

Dans cet ordre : `-variante` (`BFJ-LH`), `-T`, `_condition`, `_rôle`,
puis une `_fenêtre` (`_summer`, `_jan`, `_DJF`, `_JJASO`) ou un
`_éclatement` (`_month`, `_season`, `_yearday`), jamais les deux. Une
fenêtre restreint l'année avant tout calcul. Un éclatement, ce sont
toutes les fenêtres d'une partition de l'année.

- Une statistique sur un seul bloc est refusée : `QMNA_month` serait
  `QM_month`.
- `_H` n'entre pas dans le nom d'une variable. Il marque l'identifiant
  d'une fiche, comme le thésaurus le fait déjà (`variable/delta-QA` pour
  la fiche `delta-QA_H`).

### Les indices

Ce que la grammaire ne décompose pas, et qui a un nom établi, vit dans un
registre d'indices : `KGE`, `NSE` et leurs variantes, `Bias`,
`STD_ratio`, `BFI`, `BFM`, `FDC`, `a-FDC`, `epsilon_R`, `RAT_R`, `CR`,
`QR_ratio`. Un indice accepte une fenêtre, un éclatement, un rôle ou une
variante (`Bias_season`, `BFI-LH`). Le registre refuse un indice que la
grammaire saurait lire.

### Les places et les noms locaux

- Une place qui reçoit une série porte le nom de la variable et son
  rôle : `QJ_obs`, `QJ_sim`. Une place qui reçoit un paramètre porte la
  grandeur et son rôle : `Q_lim`. `S` reste.
- Une colonne intermédiaire porte le nom grammatical de ce qu'elle est
  (`QM` dans `QMNA`, `VC10` dans `VCN10`, `max-VCN10` pour l'actuel
  `upLim`), ou un nom local que la grammaire refuse de lire (`lowLim`
  dans `dtFlood`). Jamais un nom grammatical pour autre chose.

### Ce qu'une machine vérifie

1. Chaque variable se lit, par la grammaire ou par le registre
   d'indices. Sinon, le linter refuse la fiche.
2. Le sens d'un quantile est celui que le registre fixe pour sa
   grandeur : `p` pour un centile, rien pour "dépassé".
3. Les facettes lues s'accordent avec la classification : domaine,
   statistique, saison, et forme (un préfixe sans éclatement donne un
   `scalar`, l'éclatement `_yearday` une `curve`).
4. Deux colonnes homonymes du corpus ont le même calcul. C'est la
   signature de l'audit, devenue un test.
5. Les registres ne se recouvrent pas : aucune grandeur ne s'écrit comme
   une autre suivie d'un pas de temps, aucun indice ne se lit par la
   grammaire. Un exemple que l'épreuve a trouvé : l'humidité du sol
   `SM` se lirait `S` puis `M` si la surface `S` entrait au registre des
   grandeurs.

Les phrases (`name`, `description`) restent écrites à la main. La glose
que l'analyseur tire d'un nom sert à éprouver la grammaire, jamais à
remplir une fiche.

### L'épreuve

Un prototype d'analyseur, `scripts/nomenclature/grammar.py`, lit un nom,
le refuse avec sa raison ou en tire une glose en français.
`scripts/nomenclature/trial.py` lui fait lire trois listes (`--table`
pour la correspondance glosée, `--beyond` pour les noms hors corpus).
Mesuré le 2026-12-06 :

- **Le corpus renommé**, soit ses 505 noms. Tous se lisent. 58 fiches
  changent de sortie, 58 autres seulement d'intermédiaires, et toutes
  changent d'entrée (`Q` devient `QJ`).
- **116 noms hors du corpus**, choisis pour éprouver l'extension.
  Instantané et horaire (`QIXA`, `QIXJ`, `Q6HXA`), extrêmes mensuels
  (`QMXA`, `VCN3_month`, le `Q3J-N` mois par mois du SCHAPI), `VCN7-10`
  (le `7Q10` américain), régimes de toute grandeur (`mean-TJ_yearday`,
  `Q90_month`), variabilité (`cv-QA`), tendances mensuelles
  (`alpha-QM_month`), jours sous un seuil fourni (`dtQJ_ltlim_summer`,
  `vQJ_ltlim`), températures (`TxJXA`, `TnJNA`, `dtTnJ_lt0C` pour les
  jours de gel, `fTx90pA`), neige et eau (`tSWEJXA`, `dtTwJ_gt25C`). 112
  se lisent.
  4 sont refusés à raison : `QMNA_month` et `QSNA_JJASO` sont des
  synonymes, `delta-mean-QJ_month` empile deux réductions (et
  `delta-QM_month` dit déjà le changement du régime), `tCDD` ne dit pas
  quelle date.
- **19 noms fautifs**, tous refusés avec leur raison (`Q10J`, `Q10p`,
  `T90A`, `median-QJ`…).

`QM` et `QJ` se lisent désormais comme le débit mensuel et le débit
journalier : une table produite avant le renommage porte un `QM` ou un
`QJ` qui est un régime. Le message de l'étape 6 doit le dire.

Ce que la grammaire ne dit pas bien :

- le `QME` d'Oberlin, débit du mois le plus sec du régime, demande une
  réduction sur l'éclatement. Oberlin en fait une variate spécialisée, le
  registre d'indices peut faire de même
- le `DCE` du Sandre, débit non atteint 10 jours par an, est un quantile
  non entier (limite acceptée, voir "Ce qui est décidé")
- un quantile des seuls jours de pluie demanderait une condition sur une
  statistique
- un seuil négatif (−5 °C) n'a pas d'écriture
- une grandeur composée (`R` moins `ETP`) demande une entrée de registre

### Ce que Lou doit trancher

#### Les régimes : un préfixe et un éclatement

Tranché le 2026-12-07 pour le mois et pour le régime moyen par jour de
l'année, moyens et médians, et pour les saisons ("Ce qui est décidé").

La proposition revient sur la décision du 2026-07-23 (`dev/renaming.md`),
qui avait retiré `median-` des régimes. Un préfixe réduisait une série à
un scalaire, et `median-QJ` se lisait "médiane du régime moyen". Cette
lecture venait de ce que `QJ` était le régime. Une fois `QJ` rendu à la
série, `median-QJ_yearday` se lit "médiane des débits journaliers, pour
chaque jour de l'année", ce qui est la définition, et la règle de juillet
tient membre par membre. Le préfixe rend aussi à la moyenne
inter-annuelle le mot qu'Oberlin lui réserve : sa règle complémentaire
tait la moyenne dans le pas de temps et fait dire la moyenne statistique.
Le régime `QJ` faisait l'inverse.

Les options :

- **un préfixe et un éclatement** (recommandé), sans jeton nouveau
- un jeton de régime en position 4 (`QJR`, par exemple) : un jeton de
  plus, qui ne dit ni la statistique ni le grain, et laisse la moyenne
  inter-annuelle muette
- garder les régimes sous leurs noms et nommer la série autrement :
  écarté par la décision du 2026-12-06

Deux questions en dépendent :

- **La forme.** `_yearday` donne une courbe, 365 membres n'ayant pas de
  nom utile. `_month` et `_season` donnent aujourd'hui des membres
  (`mean-RMA_jan` …), sauf `QM`, qui est une courbe. Recommandé : des
  membres partout pour `_month` et `_season`, donc douze variables pour
  le régime mensuel du débit comme pour celui de la pluie.
- **Les régimes lissés.** `QJC10` lisse le régime, quand le nom
  `mean-VC10_yearday` décrit le régime de la moyenne glissante.
  Recommandé : calculer ce que dit le nom. Les valeurs sont quasi
  identiques pour `QJC10`, différentes pour `QJDC10`, la médiane ne
  commutant pas avec la moyenne glissante. L'autre voie est une notation
  de lissage posée après le préfixe, qui n'aurait pas d'autre emploi.

#### Les autres points

1. **Le `A` des séries éclatées** (`QMA_month` devient `QM_month`).
   Décidé avec `QM_jan` le 2026-12-06 : il ne disait plus que "une
   valeur par an", ce que fait la fenêtre.
2. **Les codes étrangers en notations.** `Rx1day`, `Rx5day`, `R20mm`
   (ETCCDI) s'afficheraient comme notations du concept, ce que
   `alignments.yaml` fait déjà pour le SCHAPI, et le nom suivrait la
   grammaire. Cela remplace la règle du §8 de garder les sigles
   internationaux tels quels, que le corpus ne suivait pas. Décidé le
   2026-12-07 ("Ce qui est décidé"), puis mis en doute le même jour par
   la longueur de noms comme `dtTnJ_lt0C` pour `FD` : à réexaminer dans
   `dev/plans/2026-12-07_grammar-review.md`.
3. **Les épisodes.** `LF`, `Flood`, `CDD`, `CWD` et la saison des
   écoulements lents gardent leur nom, définis au registre. Deux
   homonymies restent, sûres pour la machine mais pas pour un lecteur :
   `BF` est une grandeur et une saison, `center` donne la date du
   minimum (`centerLF`) ou du demi-cumul (`centerBF`). Recommandé : les
   garder, et renommer si un lecteur s'y trompe. `Flood` pourrait aussi
   devenir `HF`, symétrique de `LF`. Décidé le 2026-12-07 ("Ce qui est
   décidé"), sauf le `I` de `BFI`, tranché avec le point 4. Les deux
   homonymies sont levées le 2026-12-08 : `BF` ne désigne plus que la
   grandeur, et `center` sort de la grammaire.
4. **Les parts.** `Rl_ratio`, sortie de la fiche `RA_ratio`, est un
   rapport de moyennes. Le nom `mean-fRlA` désignerait une moyenne de
   rapports, aux valeurs proches mais pas égales. Décidé le 2026-12-07
   autrement, `_ratio` en suffixe, puis rouvert le même jour : la
   proposition de `dev/plans/2026-12-07_grammar-review.md` écrit les
   parts par `f` (`fRl` sur la chronique, `fRlA` chaque année), ce qui
   garde la distinction entre rapport de moyennes et moyenne de rapports.
5. **Deux intermédiaires qui fusionnent.** `RA-mean` devient `RA`, et
   `ET0A` devient `ETPA`, une somme au lieu d'une moyenne. Les fonctions
   qui les lisent (`elasticity`, la corrélation de Spearman de `RAT`) ne
   voient pas l'échelle, mais une année bissextile ou une lacune change
   le rapport entre somme et moyenne : des valeurs peuvent bouger à la
   marge. Recommandé.
6. **Les rôles** : `_obs` et `_sim`, ou `_ref` et `_sim` ? Décidé le
   2026-12-07 : `_obs` et `_sim` ("Ce qui est décidé").
7. **L'estimateur du débit de base.** Tranché le 2026-12-07 : aucune
   méthode par défaut, `BFJ-Wal` et `BFJ-LH` ("Ce qui est décidé").
   Le corpus en a deux. Recommandé d'abord :
   Wallingford par défaut (`BFJ`, `BFI`), Lyne-Hollick en variante
   (`BFJ-LH`, `BFI-LH`). Les minima lissés de `baseflow.py` (blocs de 5
   jours, facteur 0,9) sont la méthode de l'Institute of Hydrology de
   Wallingford, d'où vient le BFI : l'OMM le situe dans une étude
   britannique des étiages (Gustard, 1983 ; Gustard et al., 1992), avec
   ces deux paramètres (WMO-No. 1029, 2008, section 5.2, vérifié le
   2026-12-07). Les fiches de la saison des écoulements lents, qui
   n'emploient que Wallingford, ne changent pas. Présenté le 2026-12-07,
   pas tranché. `BFI` reste le nom quelle que soit la réponse.
8. **Les fenêtres `_summer` et `_winter`** couvrent toutes deux novembre.
   Décidé le 2026-12-07 : le chevauchement est voulu, les noms restent,
   le registre donne leurs dates et leur but ("Ce qui est décidé").
9. **`RAT_ET0` devient `RAT_ETP`**, et son entrée `ET0_obs` devient
   `ETPJ_obs` (décidé le 2026-12-07), par la décision sur l'ETP. Ce que sa description doit dire
   reste dans `ROADMAP.md`.
10. **Le registre** serait un fichier à côté de `topics.yaml`, lu par
    l'analyseur et par le linter : `topics.yaml` classe les variables, le
    registre les nomme. `inputs.yaml` s'y fondrait, l'unité de `QJ`
    venant de la grandeur `Q`. Recommandé.
11. **La place de l'indice d'une grandeur.** Décidé le 2026-12-07 (Lou) :
    collé à la grandeur. Les options étaient `RlA`
    (l'indice collé à la grandeur, comme `TX` et `TN` de l'ETCCDI, et la
    règle d'Oberlin pour les indices) ou `RAl` (l'indice à la fin, comme
    dans le corpus aujourd'hui et comme un indice de physique,
    `R_{A,l}`, la lecture de Lou). Jamais posée jusque-là : `RlM` et
    `RsS` étaient entrés dans les tables du mois et des saisons sans être
    signalés comme un choix. Ce qui a décidé : avec une statistique, un
    indice à la fin s'éloigne de sa grandeur et se lit comme un
    qualificatif du maximum (`RJXAl` contre `RlJXA`).

### La table de renommage (étape 3), au soir du 2026-12-08

Elle remplace le brouillon du 2026-12-06. Par familles, une ligne par
règle. La source dit d'où vient la ligne : une décision de Lou ("Ce qui
est décidé"), ou une conséquence d'une décision que personne n'avait
encore écrite. Depuis le soir du 2026-12-08,
`python scripts/nomenclature/trial.py --table` donne la table entière,
membres et intermédiaires compris, aux décisions de la relecture, et
c'est elle qui fait foi. Celle-ci en garde les familles.

```
aujourd'hui                     proposé                         source       confiance  valeurs
Q, R, Rl, Rs, T, ETP            QJ, RJ, RlJ, RsJ, TJ, ETPJ      décidé       haute      inchangées
Q_obs, Q_sim, R_obs, T_obs …    QJ_obs, QJ_sim, RJ_obs, TJ_obs  décidé       haute      inchangées
ET0_obs                         ETPJ_obs                        décidé       haute      inchangées
QJ, QJD                         mean-QJ_yearday,                décidé       haute      inchangées
                                median-QJ_yearday
QJC10                           mean-Q10J_yearday               décidé       haute      à la marge
QJDC10                          median-Q10J_yearday             décidé       haute      changent
QM (une courbe)                 mean-QM_month (12 membres)      décidé       haute      à la marge
QMA_month, QSA_season           QM_month, QS_season             décidé       haute      inchangées
QSA_JJASO                       QS_JJASO                        décidé       haute      inchangées
RMA_month, TSA_season, ETP…     RM_month, TS_season, ETP…       décidé       haute      inchangées
RAl, RAs, RMAl_month …          RlA, RsA, RlM_month …           décidé       haute      inchangées
QNA (_summer, _winter)          QJNA                            décidé       haute      inchangées
VCN3, VCN10, VCN30 (fenêtres)   Q3JNA, Q10JNA, Q30JNA           décidé       haute      inchangées
VCX3, VCX10                     Q3JXA, Q10JXA                   décidé       haute      inchangées
tVCN10, tVCX3, tVCX10           tQ10JNA, tQ3JXA, tQ10JXA        décidé       haute      inchangées
VCN10-5, VCN30-2                Q10JNA-5, Q30JNA-2              décidé       haute      inchangées
Q90, Q50, Q10                   Q10p, Q50p, Q90p                décidé       haute      inchangées
Q01A, Q05A … Q99A               Q99pA, Q95pA … Q01pA            décidé       haute      inchangées
RCXA1, RCXA5                    RJXA, R5JXA                     décidé       haute      inchangées
dtRA20mm, dtRMA20mm_month …     dtRA_ge20mm, dtRM_ge20mm_month  décidé       haute      inchangées
dtCDDA, dtCWDA et déclinaisons  dtxRA_lt1mm, dtxRA_ge1mm …      décidé       haute      inchangées
Rl_ratio, Rs_ratio              fRl, fRs                        décidé       haute      inchangées
RAl_ratio, RAs_ratio            fRlA, fRsA                      décidé       haute      inchangées
startLF, endLF, dtLF            startxLF-Q10JNA,                décidé       haute      inchangées
                                endxLF-Q10JNA, dtxLF-Q10JNA
centerLF                        txLF-Q10JNA                     décidé       haute      inchangées
vLF                             vdxLF-Q10JNA                    décidé       haute      changent
startBF, centerBF, endBF        tBFA-Wal_10p, _50p, _90p        décidé       haute      voir (a)
dtBF                            dtBFA-Wal_10p90p                décidé       haute      voir (a)
vBF                             vBFA-Wal                        décidé       haute      inchangées
BF-Wal, BF-LH                   BFJ-Wal, BFJ-LH                 décidé       haute      inchangées
BFI-Wal, BFI-LH                 fBF-Wal, fBF-LH                 décidé       haute      inchangées
fQ01A, fQ05A, fQ10A             fQA_gtQ99p, _gtQ95p, _gtQ90p    décidé       haute      inchangées
KGE, KGEsqrt                    KGE-Gupta, KGEsqrt-Gupta        décidé       haute      inchangées
epsilon_R, epsilon_T …          epsilon-R, epsilon-T …          décidé       haute      inchangées
RAT_R, RAT_T, RAT_ET0           RAT-R, RAT-T, RAT-ETP           décidé       haute      inchangées
BFM                             BFM-Wal                         conséquence  haute      inchangées
dtFlood                         dtFlood-Wal                     conséquence  moyenne    inchangées
```

Les formes préfixées suivent leur base (`delta-QNA` devient
`delta-QJNA`, `median-centerBF` devient `median-tBFA-Wal_50p`), et les
fenêtres suivent la variante (`startxLF-Q10JNA_summer`).

(a) Inchangées par le renommage. Le défaut de calcul relevé le même jour
les changera pour les années à lacune
(`dev/audits/2026-12-08_names-and-computations.md`).

`BFM` est calculé sur le débit de base de Wallingford, que son nom tait.
La décision du 2026-12-07, aucune méthode par défaut, lui donne sa
variante comme à `BFI-Wal`.

Les intermédiaires :

```
aujourd'hui                proposé                          source            confiance
RC5                        R5J                              décidé            haute
QMA                        QM                               décidé            haute
QSA_DJF, RSA_DJF, TSA_DJF  QS_DJF, RS_DJF, TS_DJF …         décidé            haute
upLim                      max-Q10JNA (_summer, _winter)    décidé            haute
lowLim (fQ01A …)           Q99p, Q95p, Q90p                 décidé            haute
lowLim (dtFlood)           reste local                      décidé            haute
Qlim, QlimM                restent locaux                   décidé            haute
BFA (dans BFM)             mean-BFJ-Wal_yearday             décidé            haute
dQ, dQXA                   QrJ-Wal, QrJXA-Wal               conséquence       haute
VC10 (et VC3, VC30)        Q10J (Q3J, Q30J)                 décidé            haute
RA-mean, RSA-mean_DJF …    iRA, iRS_DJF …                   décidé            haute
ET0A                       iETPA                            décidé            haute
```

`dQ` est le débit rapide, débit moins débit de base de Wallingford
(`quickflow`) : même conséquence que pour `BFM`, et de même pour
l'épisode `Flood`, qui le lit. Garder `dtFlood` nu en ferait le membre
par défaut, ce que la décision du 2026-12-07 refuse. Une saison
s'écrit toujours avec sa saison (`QS_DJF`) : `QS` seul est refusé.

Ne changent pas : `QA`, `QMNA`, `QJXA`, `tQJXA`, `QMNA-5`, `QJXA-10`,
`mean-QA`, les tendances, `NSE` et ses voisins, `Bias`, `STD_ratio`,
`CR`, `QR_ratio`, `FDC`, `a-FDC`.

Les fiches qui regroupent des variables (`allLF` et ses six
déclinaisons, `RA_all`, `RA_ratio`) disparaissent, et douze fiches sont
créées ("Ce qui est décidé", point 12).

Mesuré le 2026-12-08, avant la relecture de Lou, par
`scripts/nomenclature/trial.py`, mis aux décisions et aux propositions
du matin, puis repris après une relecture
indépendante (deux écritures d'un même calcul acceptées, `Flood` sans
sa méthode, une condition double lue sans règle) : les 505 noms du
corpus se lisent tous une fois convertis, 113 fiches changent de sortie
et 17 seulement d'intermédiaires. 147 noms hors du corpus, dont ceux
tirés de l'ETCCDI, de DRIAS et de ClimPACT, se lisent. 57 noms fautifs
sont refusés, chacun avec sa raison, dont 7 au seul titre des
propositions du jour (`fQ01A`, `fTx90pA` …).

### Ce que le prototype doit reprendre (relevé le 2026-12-08)

> **Fait le 2026-12-08** : l'analyseur lit le registre et suit chacun
> des points ci-dessous, la table se régénère par
> `scripts/nomenclature/trial.py --table` et
> `tests/test_nomenclature.py` la tient. Détail :
> `dev/plans/2026-12-08_nomenclature-application.md`, étapes A2 à A4.

Une copie de `scripts/nomenclature/grammar.py`, modifiée le 2026-12-08
pour éprouver les décisions du jour et non gardée, lisait les 487 noms
du corpus convertis et les cas d'extension. Ce qu'il faut y porter :

- `p` pour tous les quantiles, le sens par grandeur retiré du registre
- plus de jeton `VC` : `Q10J`, `Q10JNA`, et la variante de `LF` en
  `-Q10JNA` (`-Q\d+JNA`, `-QJNA`, `-QMNA`)
- plus d'exception `BFI` : `fBF-Wal` se lit comme `fRl`
- une durée est un nombre suivi de `J` (`_ge3J`), et non un nom qui finit
  par `J` (`Q10J`)
- un seuil peut être tout nom de variable lisible (`_ltQMNA`), et un seuil
  composé se lit entre parenthèses, par la même grammaire. Des
  parenthèses autour d'un seuil simple sont refusées
- la durée minimale après la condition sur les valeurs, à cette seule
  place (l'ordre inverse est encore accepté), et permise sur un agrégat
  (`TxA_gt30C_ge3J`, encore refusé)
- la mesure `n`, `nx` refusé, et `x` sur les abréviations (`dtxLF`,
  `txLF`, `t` suivi de `x` daté au minimum de l'épisode)
- les variantes d'indices en lettres (`epsilon-R`, `RAT-R`, `KGE-Gupta`)
- la forme développée d'une abréviation, qui demande `Q10JA` (une moyenne
  glissante suivie du grain) et `tx` suivi d'une statistique
- les registres écrits en dur sortent dans `src/card/nomenclature.yaml`
  (point 11), que le prototype lit et que le linter lira à
  l'application, avec les propriétés des grandeurs et ce qu'exige chaque
  mesure
- la table ne nomme plus les neuf fiches qui regroupent des variables,
  et liste les douze fiches à créer à leur place (point 12)

Puis régénérer la table (`trial.py --table`) et la confronter à la table
tenue à la main ci-dessus.

## Ce que la famille unique permettra ensuite

Repartir d'une variable intermédiaire déjà calculée, par exemple
`QMNA-5` depuis une table de `QMNA` sans repasser par le débit
journalier. Noté dans `ROADMAP.md`, hors de ce plan, parce que ce plan en
pose seulement la condition : des intermédiaires qui portent le nom de la
variable qu'ils sont.
