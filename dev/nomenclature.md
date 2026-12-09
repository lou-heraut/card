> **Statut : norme révisée le 2026-12-08, appliquée au corpus le
> 2026-12-09** (étape B3 de
> `dev/plans/2026-12-08_nomenclature-application.md`). Seule référence
> pour nommer une variable de card et rédiger ses métadonnées. Elle
> remplace la norme du 2026-07-15. Les décisions qui la fondent, leur
> ordre et leurs raisons sont dans `dev/plans/2026-12-06_nomenclature.md`
> ("Ce qui est décidé"), la recherche dans
> `dev/plans/2026-12-07_grammar-review.md`. Les anciens noms des sorties
> sont dans `tests/data/former_names.json`, et la table entière se
> régénère au commit 34bf875, qui précède le renommage
> (`python scripts/nomenclature/trial.py --table`).
> Le vocabulaire lisible par une machine est `src/card/nomenclature.yaml`
> : ce fichier-ci dit les règles, celui-là les jetons. Toute correction
> de fiche cite la règle qu'elle applique.

# La nomenclature des variables de card

## Ce qu'un nom doit tenir

- **Une seule famille de variables.** Les séries de base (`QJ`, le débit
  journalier), les colonnes intermédiaires et les sorties des fiches se
  nomment par la même grammaire (`dev/decisions.md`, "Le thésaurus a ses
  propres adresses"). C'est ce qui permettra de repartir d'une variable
  déjà calculée.
- **Un nom, un calcul.** Le même nom désigne le même calcul partout, et
  un calcul n'a qu'une écriture : quand deux seraient possibles, la
  grammaire en refuse une et dit laquelle employer.
- **Le nom est exact, la notation d'affichage est simple.** Le nom dit
  le calcul sans ambiguïté, quitte à être long (`dtBFA-Wal_10p90p`).
  Une fiche peut déclarer en plus une notation d'affichage, plus courte
  et assumée moins précise (`alt_variable`, plus bas).
- **Les codes établis sont des notations, jamais des noms.** `VCN10`,
  `BFI`, `Q90`, `Rx1day`, `CDD` se contredisent d'un référentiel à
  l'autre (`CDD` compte des jours secs pour l'ETCCDI, des degrés-jours
  pour DRIAS). Ils vivent dans `alt_variable` et dans
  `src/card/alignments.yaml`. Le SCHAPI fait le même choix : HydroPortail
  affiche `Q3J-N (VCN3)`, la grammaire d'abord.
- **Le nom ne classe pas.** Ce qui réunit les définitions sœurs d'une
  notion (les étiages à seuil fixe et ceux de `LF`, les méthodes du débit
  de base) est la classification (`dev/topics.md`), pas le nom.
- **La procédure reste hors du nom** : le début de l'année hydrologique,
  la période, les seuils de lacunes, la formule de l'ETP, la loi ajustée,
  la période de base d'un centile, et ce que les sources traitent comme
  une option d'un même indice (une suite sèche qui passe d'une année à
  l'autre, un cumul sur cinq jours finissant ou centré). Ce qui entre
  dans le nom : une fenêtre partielle, un seuil, une période de retour,
  une méthode, et les jours qui entrent dans un centile, que les sources
  nomment autrement d'une définition à l'autre.

## Le fondement : Oberlin

La grammaire descend du système d'Oberlin (CEMAGREF, 1992), dont la
transcription est dans `dev/references/oberlin-1994.md` : une grandeur,
un pas de temps, une statistique et la saison où on la prend (`QMNA`,
`QJXA`). card en garde deux principes.

- **La définition se lit de l'intérieur vers l'extérieur** : la grandeur
  d'abord, puis le temps, la statistique, et seulement ensuite les
  détails (période de retour, méthode). Le `name` suit le même ordre
  (R1).
- **Le mot "moyenne" est réservé à la statistique.** La moyenne dans le
  pas de temps est implicite : un débit mensuel est la moyenne du mois.
  Plus exactement, une case vide vaut l'intégrale de la grandeur sur le
  pas de temps, dans son unité naturelle : une moyenne pour le débit et
  la température, un cumul pour la pluie et l'ETP (le tableau 1
  d'Oberlin met `QA` et `PA` côte à côte). Le registre le dit pour
  chaque grandeur (`integration`), et le contrôle d'accord le confronte
  au calcul.

card s'écarte d'Oberlin sur `R` pour la pluie (le sigle de l'OMM, groupe
SYNOP `6RRRtR`, vérifié le 2026-08-04), sur les préfixes qui écrivent ses
fonctions statistiques (`mean-QA` est son `m(QA)`), et sur les quantiles,
qu'il écrit `Pq` et card avec `p`.

## La forme d'un nom

De gauche à droite, chaque morceau facultatif sauf le cœur, dans cet
ordre et à cette seule place :

```
préfixes-  mesure x  cœur  -variante  -retour  _part  _condition  _durée  _rôle  _fenêtre
                         QMNA                -5
delta-                   QJNA                                                     _summer
           t             QJXA
mean-                    QJ                                                       _yearday
           dt x          RA                          _lt1mm
           dt            TxS                         _gt30C       _ge3J           _JJA
           t             BFA      -Wal               _10p
           start x       LF       -Q10JNA                                         _summer
                         KGE      -Gupta
                         QJ                                               _obs
```

Le cœur dit ce qui se passe dans l'année, les préfixes ce qui se calcule
sur toute la chronique, les suffixes précisent. Un nom se lit de
l'extérieur vers l'intérieur : `median-txLF-Q10JNA_winter` est la
médiane, sur la chronique, de la date du minimum dans le plus long
épisode de basses eaux de chaque année, dans la fenêtre de l'étiage
hivernal.

Le cœur est l'une de cinq choses :

- une **grandeur** suivie de son pas de temps, de sa statistique ou d'un
  quantile (`QJXA`, `Q10JNA`, `Q10p`)
- une **abréviation** du registre (`LF`)
- un **objet** du registre que la grammaire n'écrit pas (`Flood`)
- un **indice** lu en entier (`KGE`, `a-FDC`)
- un **paramètre** fourni par l'appel (`S`, `ref_start`)

## Le cœur : la grandeur et son grain

### Les grandeurs

Un registre fermé (`src/card/nomenclature.yaml`, `quantities`) : `Q` le
débit, `BF` le débit de base, `Qr` le débit rapide, `R` les
précipitations, `Rl` et `Rs` leurs parts liquide et solide, `T` la
température de l'air, `ETP` l'évapotranspiration potentielle. Réservées,
sans fiche encore : `Tn` et `Tx`, températures minimale et maximale du
jour, et `Tr`, leur écart. L'indice d'une grandeur est en minuscule et
collé à elle (`RlA`, `TnJXA`), ce qui le sépare du `X` de maximum.

Une grandeur dit ce qu'elle est : son unité, une seule fois, son
intégration (moyenne ou cumul), la grandeur dont elle est une part
(`Rl` dans `R`, `BF` dans `Q`), si un volume s'en écoule, et sa formule
si elle est dérivée (`Qr = Q − BF`). Le débit de base et le débit rapide
n'ont pas de méthode par défaut : leur nom l'écrit (`BFJ-Wal`,
`QrJ-LH`).

### La règle du grain

La lettre de pas de temps qui suit la grandeur dit le **grain du
résultat** : `A` une valeur par an, `S` par saison, `M` par mois, `J`
par jour, `H` par heure, `I` la valeur instantanée. Aucune lettre : la
chronique entière (`Q10p`, `fRl`). La série
journalière est sous-entendue : `QA` est la moyenne des débits
journaliers de l'année, `Q90pA` leur centile 90 de l'année.

Le grain de la série ne s'écrit que **devant une statistique**, comme
chez Oberlin : `QJXA` est le maximum de l'année des débits journaliers,
`QMNA` le minimum de l'année des débits mensuels.

- `S` demande une saison du calendrier, par une fenêtre ou par
  l'éclatement `_season` : `QS_DJF`, `QS_season`, `QS_JJASO`. `QS` seul
  est refusé, `QS_jan` est `QM_jan`, et une fenêtre d'objet hydrologique
  restreint l'année (`QA_summer`, et non `QS_summer`).
- Un pas annuel restreint à un mois ou à une saison du calendrier est
  refusé : c'est `QM_jan`, `QS_DJF`, et non `QA_jan`. De même, un pas
  annuel éclaté : `dtxRM_lt1mm_month`, et non `dtxRA_lt1mm_month`.
- Une statistique sur un seul bloc est refusée : `QMNA_month` serait
  `QM_month`.
- Une statistique ne suit jamais un pas annuel (`QAXA` est refusé), et
  garde sa période `A` sous une fenêtre, qui restreint l'année :
  `Q10JNA_summer`, `QJXA_jan` (le maximum des jours de janvier de chaque
  année).

### La moyenne glissante

Un nombre de jours suivi de `J` (ou d'heures suivi de `H`) dit une
fenêtre glissante centrée, moyenne pour une grandeur qui se moyenne,
cumul pour une grandeur qui se cumule : `Q10J` est le débit moyen sur
dix jours glissants, `R5J` la pluie cumulée sur cinq jours. Ses extrêmes
annuels s'écrivent comme les autres : `Q10JNA` (la notation `VCN10`),
`Q3JXA` (`VCX3`), `R5JXA` (`Rx5day`). Une fenêtre d'un pas est refusée
(`Q1J` est `QJ`).

### La statistique

`N` le minimum, `X` le maximum, toujours suivis de la période où on les
prend : `A` l'année, `J` le jour, ce dernier seulement après une série
infra-journalière (`QIXJ`, le maximum du jour du débit instantané).

### Les quantiles

Tous les quantiles sont des centiles, au sens du non-dépassement,
écrits sur deux chiffres suivis de `p` : `Q10p` est le débit journalier
non dépassé 10 % du temps, celui que l'usage hydrologique dit "dépassé
90 % du temps" et note `Q90`. C'est le sens de la norme d'Oberlin (`Pq`,
du minimum en `P0` au maximum en `P100`), du SCHAPI (`QJ0,1`) et de DRIAS
(`TXQ90`). L'habitude hydrologique reste dans la notation d'affichage et
dans les phrases des fiches (R3). Le `p` est obligatoire : un nombre nu
se lirait au sens hydrologique, que garde l'affichage.

- Sans lettre, un centile se prend sur la chronique (`Q10p`), avec `A`
  chaque année (`Q10pA`), avec `M` ou `S` chaque mois ou chaque saison
  (`Q10pM`, `Q10pS_DJF`).
- `Q00p` est refusé, c'est un minimum. La médiane des débits journaliers
  de la chronique est `Q50p`, et `median-QJ` est refusé.
- Un régime de centiles s'écrit avec l'éclatement (`Q10p_month`), sauf
  la médiane, qui garde le préfixe de sa famille (`median-QJ_yearday`,
  et non `Q50p_yearday`).
- Les jours qui entrent dans un centile s'écrivent. Sans autre mention,
  tous les jours de la série, comme chez DRIAS. Une condition qui suit
  le centile restreint les jours qui y entrent : `R95p_ge1mm` est le
  centile des seuls jours d'au moins 1 mm, celui du `R95pTOT` de
  l'ETCCDI. `_yearday` donne un centile par jour calendaire :
  `Tx90p_yearday`, 365 valeurs, est le seuil du `TX90p` de l'ETCCDI.
- Une mesure sur un quantile est refusée : la part des jours au-dessus
  d'un centile s'écrit par une condition (`fTxA_gtTx90p`, et non
  `fTx90pA`).
- Un quantile non entier (le `DCE` du Sandre, 2,74 %) n'a pas
  d'écriture. Limite acceptée : la courbe `FDC` les donne tous.

### Les séries de base

Ce que prennent les fiches, au pas journalier : `QJ`, `RJ`, `RlJ`,
`RsJ`, `TJ`, `ETPJ`. Leurs libellés sont écrits à la main dans le
registre (`base_series`).

## Les mesures

Une mesure, en minuscules et collée au cœur, mesure un objet de chaque
grain : une date, une durée, un volume, une part. Le cœur commence par la
majuscule de la grandeur, et l'œil coupe entre les deux (`dtxTxA_gt25C`).

```
mesure  ce qu'elle mesure                        ce qu'elle exige              exemples
t       la date de l'extrême, ou d'une part      une statistique ou une part   tQJXA, tQ10JNA, tBFA-Wal_10p
start   le premier jour                          une condition ou un épisode   startTnA_lt0C, startxLF-Q10JNA
end     le dernier jour                          une condition ou un épisode   endxQA_ltQ30p
dt      un nombre de jours                       une condition, un épisode     dtRA_ge20mm, dtBFA-Wal_10p90p
                                                 ou deux parts
n       un nombre d'épisodes                     une condition ou un épisode   nTxA_gt30C_ge3J, nLF-Q10JNA
v       le volume écoulé                         une grandeur qui s'écoule     vBFA-Wal, vQA
vd      le volume d'écart au seuil               une condition ou un épisode   vdxLF-Q10JNA
f       une part du temps, ou de la grandeur     une condition, ou une         fQA_gtQ99p, fRl, fBF-Wal
        mère                                     grandeur partielle
c       la part du cumul tombée les jours        une condition, et une         cRA_gtR95p, cQA_gtQ90p
        retenus                                  grandeur qui se cumule
                                                 ou s'écoule
i       le cumul divisé par le nombre de jours   une grandeur qui se cumule    iRA, iRA_ge1mm, iETPA
        retenus
```

- **`x`, le plus long épisode**, se colle à la mesure : `dtxRA_lt1mm` est
  la plus longue suite de jours secs. Il demande une condition et se
  prend avec `start`, `end`, `dt`, `v`, `vd`, et `t` devant une
  statistique (la date de l'extrême dans le plus long épisode). Ce n'est
  pas la statistique `X` : pour `dt` il revient au maximum, pour `start`
  non. `nx` est refusé, le plus long épisode étant un seul. Sans `x`,
  `start` est le premier jour où la condition tient, `end` le dernier.
- **`t`** date un extrême (`tQJXA`) ou une part du volume annuel écoulé
  (`tBFA-Wal_50p`, le jour où la moitié du débit de base de l'année est
  passée). Avec une condition, il demande `x` et une statistique. Sinon
  `start` ou `end` disent quelle date.
- **`v` et `vd`** : `v` est le volume écoulé d'un débit, en hm³ (`vQA`
  est le `Vtotal` de l'OMM, `vBFA-Wal` son `Vbase`, WMO-No. 1029, section
  5.2). `vd` est le volume d'écart à un seuil : le déficit dessous, le
  dépassement dessus.
- **`f`** est une fraction, la part d'un tout. Suivie d'une condition,
  la part du temps (`fRA_ge1mm`). Suivie d'une grandeur partielle sans
  condition, la part de la grandeur mère (`fRl`, la part liquide de la
  pluie sur la chronique, `fRlA` chaque année, `fBF-Wal` l'indice de débit
  de base). CF, l'OMM et la norme ISO 80000-1 réservent "fraction" à la
  part d'un tout. `_ratio` reste aux rapports de deux grandeurs
  distinctes (`QR_ratio`, `STD_ratio`), et `Rl_ratio` est refusé.
- **`c`** est le mot de ClimPACT ("contribution"). `cRA_gtR90pA` est le
  `PFL90` de DRIAS : la pluie des jours au-dessus du centile 90 de
  l'année, sur la pluie de l'année.
- **`i`** est refusée sur une grandeur qui se moyenne (`iQA` est `QA`).
  `iRA_ge1mm` est le `SDII` de l'ETCCDI et le `PINT` de DRIAS.
- Une mesure sur une statistique est refusée, sauf `t`. Une mesure sur
  la série journalière aussi : le cœur dit le grain (`dtRA_ge20mm`, et
  non `dtRJ_ge20mm`).
- La mesure `n` compte des épisodes dans l'année. Le préfixe `n-` compte
  des années sur la chronique (`n-QJXA-10`) : le même geste à deux
  niveaux, et la position dit lequel.

## Les conditions

Une condition porte sur les valeurs de chaque jour, et le cœur dit le
grain du résultat : `dtRA_ge20mm` compte, chaque année, les jours de
pluie d'au moins 20 mm.

- **L'opérateur s'écrit toujours** : `_lt`, `_le`, `_gt`, `_ge` (plus
  petit, plus petit ou égal, plus grand, plus grand ou égal), comme chez
  ClimPACT et xclim. Sur une pluie mesurée au dixième de millimètre,
  `≥` et `>` ne comptent pas les mêmes jours.
- **Le seuil** est collé à l'opérateur. Un nombre entier et l'unité de
  seuil de la grandeur (`_ge20mm`, `_lt0C`), `m` pour un nombre négatif
  (`_ltm2C`, comme le `TNltm2` de DRIAS), `lim` pour un seuil fourni en
  colonne (`dtQA_ltlim`), ou le nom d'une variable, grandeur comprise
  (`_gtQ99p`, `_gtTx90p`). Le débit n'a pas d'unité de seuil : un débit
  fixe ne se compare pas d'une station à l'autre, et se fournit par
  `lim`. Seul son zéro s'écrit nu (`fQ_le0`). Une grandeur qui a une
  unité de seuil écrit aussi son zéro avec elle (`_gt0mm`, `_lt0C`), pour
  qu'il n'ait qu'une écriture. La casse d'un jeton ne dépend pas de sa
  position, même si `_ltlim` se lit moins bien.
- **Le grain du seuil** suit la règle du grain : sans lettre, sur la
  chronique ou la période de référence donnée à l'exécution
  (`dtRA_gtR99p`, le `RRR99` de DRIAS), avec `A`, sur l'année même
  (`cRA_gtR90pA`).
- **Un seuil composé s'écrit entre parenthèses** : un seuil qui porte un
  préfixe ou un suffixe se délimite (`dtQA_lt(QMNA-5)`,
  `dtQA_lt(mean-QA)`, `fTxA_gt(Tx90p_yearday)`, le `TX90p` de l'ETCCDI,
  `RA_gt(R95p_ge1mm)`). Un seuil simple reste sans parenthèses, et des
  parenthèses autour de lui sont refusées. C'est l'écriture de la lignée
  de card : Oberlin note `m(v)` et `Fs(QJXH)`, le SCHAPI `QM-N(5)`. Sans
  elles, `dtQA_ltQMNA-5` lirait `-5` comme la période de retour de toute
  la variable. Un nom à parenthèses passe dans un lien, une fiche YAML,
  une colonne pandas et une adresse du thésaurus, et demande des
  guillemets dans un terminal.
- **Le seuil est une valeur de la grandeur** : de la même grandeur ou de
  sa grandeur mère, sans mesure, et dans son unité (`dtRA_ge20C` est
  refusé).
- **Une seule condition sur les valeurs.** Deux se liraient sans règle :
  `cRA_gtR95p_ge1mm` est refusé, et la population du centile s'écrit dans
  le seuil (`cRA_gt(R95p_ge1mm)`).
- **La durée minimale d'un épisode** est une condition dont l'unité est
  le jour, `_ge3J`, après la condition sur les valeurs et à cette seule
  place : `dtTxA_gt30C_ge3J` compte les jours des épisodes d'au moins 3
  jours au-dessus de 30 °C, `nTxA_gt30C_ge3J` ces épisodes,
  `dtTxA_gt(Tx90p_yearday)_ge6J` est le `WSDI`. Seul `_ge` s'écrit : c'est
  une durée minimale, comme la fenêtre de xclim et le "at least 6
  consecutive days" du WSDI.
- Une condition sur une série ou une statistique est refusée
  (`QJXA_gtQ10p`), sauf derrière `tx`. Une condition sur un agrégat le
  restreint aux jours retenus : `RA_ge1mm` est le cumul des jours d'au
  moins 1 mm, `TxA_gt30C_ge3J` la moyenne des `Tx` des jours des épisodes.

## Les abréviations et les objets du registre

### Les abréviations

Une abréviation remplace un morceau de nom répété dans une famille de
variables, quand sa forme développée est longue. Elle est définie par
cette forme, que le registre écrit et que la machine connaît, et la
forme longue est refusée comme doublon.

`LF`, les basses eaux, est la seule. Elle désigne tous les épisodes de
l'année où le débit reste inférieur ou égal au plus grand de ses
minimums annuels. Sa variante nomme ce minimum annuel, du débit
journalier ou d'une moyenne glissante, et la série comparée est celle
dont il est le minimum : `Q10J` pour `Q10JNA`, le débit journalier pour
`QJNA`. Un minimum mensuel (`QMNA`) n'en est pas une : ses épisodes se
compteraient en mois.

```
startxLF-Q10JNA_summer   =  startxQ10JA_le(max-Q10JNA_summer)_summer
txLF-Q10JNA              =  txQ10JNA_le(max-Q10JNA)
startxLF-QJNA            =  startxQA_le(max-QJNA)
```

- `x` choisit le plus long épisode, comme pour une suite sèche :
  `startxLF-Q10JNA`, `endxLF-Q10JNA`, `dtxLF-Q10JNA`, `vdxLF-Q10JNA`, et
  `txLF-Q10JNA`, la date du minimum dans le plus long épisode.
- Sans `x`, la mesure porte sur tous les épisodes : `nLF-Q10JNA` compte
  les épisodes, donc les rebonds d'étiage, `dtLF-Q10JNA` les jours sous
  le seuil dans l'année, `startLF-Q10JNA` le premier jour du premier
  épisode. `tLF-Q10JNA` est refusé : le minimum de tous les
  épisodes est le minimum annuel, `tQ10JNA`.
- La fenêtre s'écrit une fois, pour l'épisode et pour son seuil.
- Un épisode donne une valeur par an, sans lettre de grain.
- `CDD` et `CWD` ne passent pas le test : leur forme développée est
  courte (`dtxRA_lt1mm`), elles n'ont qu'une mesure d'usage, et `CDD`
  désigne des degrés-jours chez DRIAS. Les étiages à seuil fixe non plus
  (`startxQA_ltQ30p`, `nQA_ltQ30p`) : leurs noms sont courts, et la
  classification les réunit aux `LF`.

### Les objets

Un objet du registre porte toute sa définition, sélection comprise, et
`x` lui est refusé. `Flood` est l'épisode où le débit rapide reste
au-dessus de la moitié de son maximum annuel, celui qui contient ce
maximum. Sa variante est la méthode du débit rapide (`dtFlood-Wal`).
`tFlood-Wal` est refusé : c'est `tQrJXA-Wal`. C'est un événement, quand
`LF` est une période. `HF` est réservé au vrai symétrique de `LF`, une
période de hautes eaux au-dessus d'un seuil.

En réserve, sans fiche : `GS`, la saison de croissance. Les vagues de
chaleur et de froid (`HW`, `CW`), abréviations à variantes comme `LF`,
se concevront avec la première fiche qui en a besoin : "vague de
chaleur" recouvre au moins six définitions.

## Les préfixes

Un préfixe porte sur toutes les valeurs de la série, sur la chronique ou
sur la période, et se sépare du reste par un tiret.

```
mean-     moyenne                  median-   médiane
min-      minimum                  max-      maximum
sd-       écart-type               cv-       coefficient de variation
alpha-    pente de la tendance     hyp-      significativité de la tendance (devant alpha- seulement)
delta-    changement entre la période de référence et l'horizon
n-        nombre d'années au-delà d'un seuil, dans le sens de l'extrême
rp-       période de retour d'un seuil
```

- Une seule réduction par nom, sauf `hyp-alpha-`, et `delta-` ou `n-`
  devant un niveau de retour (`delta-QJXA-10`, `n-Q10JNA-5`). `n-` n'a de
  sens que devant un niveau de retour, qui est son seuil.
- Un préfixe s'applique à un indice comme à toute variable
  (`delta-KGE-Gupta`).
- **Les régimes** sont une réduction pour chaque position dans l'année,
  sans jeton nouveau : `mean-QJ_yearday` est le régime moyen journalier,
  `median-QJ_yearday` le médian, `mean-QM_month` le régime mensuel
  (le débit de chaque mois, puis sa moyenne sur la période, chaque année
  pesant pareil), `mean-Q10J_yearday` le régime de la moyenne glissante.
  `mean-QJ_month`, la moyenne directe des débits journaliers de chaque
  mois, est un autre calcul, qui donne plus de poids aux mois complets :
  il se lit, et le corpus ne le garde pas.
- `min-QJ` est le plus faible débit journalier de la chronique, le
  `QJ(Min)` du SCHAPI.

## Les suffixes

- **La variante**, `-` suivi de lettres : une méthode (`BFJ-Wal`,
  `KGE-Gupta`), une grandeur (`epsilon-R`, `RAT-ETP`), ou un nom de
  variable (`startxLF-Q10JNA`). Une définition parmi d'autres d'une même
  notion se nomme par sa variante, **sans membre par défaut** : `KGE`
  seul et `BFJ` seul sont refusés. Les méthodes ont leur section au
  registre, avec leur libellé et leur référence.
- **La période de retour**, `-` suivi de chiffres : `QMNA-5`, comme le
  `QMNA5` du Sandre et le `QM-N(5)` du SCHAPI. Après un tiret, des
  lettres disent une variante, des chiffres une période de retour, si
  bien que `KGE-2012` serait "de retour 2012 ans". Elle se prend sur une
  valeur par an, et vaut au moins 2 ans : à 1 an, la valeur serait
  atteinte chaque année. La position dit le sens du
  calcul : derrière, le niveau pour une période donnée (`QMNA-5`),
  devant, la période pour un seuil donné (`rp-QMNA`).
- **La part du volume**, `_10p` ou `_10p90p`, pour les dates du
  calendrier de l'écoulement annuel, chaque jour pesant son débit :
  `tBFA-Wal_10p`, `tBFA-Wal_50p`, `tBFA-Wal_90p` (le `hfd_mean` de
  CAMELS sur le débit total serait `tQA_50p`), et `dtBFA-Wal_10p90p` les
  jours entre deux parts, dans l'ordre croissant. `t` en prend une, `dt`
  deux.
- **La condition et la durée**, plus haut.
- **Le rôle** : `_obs`, `_sim`, `_lim` (plus bas).
- **La fenêtre ou l'éclatement**, jamais les deux. Une fenêtre restreint
  l'année avant tout calcul. Celles du calendrier s'écrivent par leurs
  mois : `_jan` … `_dec`, `_DJF`, `_MAM`, `_JJA`, `_SON`, `_JJASO`. Celles
  d'un objet hydrologique portent un nom, et le registre donne leurs
  dates et leur but : `_summer` (du 1er mai au 30 novembre) et `_winter`
  (du 1er novembre au 30 avril) cherchent l'étiage estival et l'étiage
  hivernal, et leur chevauchement en novembre est voulu
  (`dev/decisions.md`). Un éclatement, ce sont toutes les fenêtres d'une
  partition de l'année : `_month` (membres `QM_jan` …), `_season`
  (membres `QS_DJF` …), `_yearday` (une courbe de 365 valeurs).
- `_H` n'entre pas dans le nom d'une variable : il marque l'identifiant
  d'une fiche à horizon (`delta-QA_H` produit `delta-QA`).

## Les indices

Ce que la grammaire ne décompose pas, et qui a un nom établi, est lu en
entier par le registre (`indices`) : `KGE`, `KGEsqrt`, `NSE`, `NSElog`,
`NSEsqrt`, `NSEinv`, `Bias`, `STD_ratio` (le α de `KGE-Gupta`), `CR`,
`CRS`, `QR_ratio`, `BFmag`, `FDC` et ses colonnes `FDC_p` et `FDC_Q`,
`a-FDC`, `epsilon` et `RAT`. Le registre refuse un indice que la
grammaire saurait lire.

- Un indice accepte une variante, un rôle, une fenêtre ou un éclatement
  (`KGE-Gupta`, `epsilon-R_season`, `Bias_season`), jamais une mesure,
  une condition ni une période de retour.
- Les variantes déclarées : `KGE` et `KGEsqrt` prennent la version de
  leur définition (`-Gupta` pour Gupta et al., 2009, `-Kling` pour
  Kling et al., 2012, `-Tang` pour Tang et al., 2021), `BFmag` sa méthode
  de débit de base, `epsilon` et `RAT` la grandeur de référence
  (`epsilon-R`, `RAT-ETP`).
- Un indice pris chaque année n'a pas d'écriture. `BiasA`, le biais de
  chaque année dans les fiches `RAT`, reste un nom local.
- La magnitude du débit de base s'écrit `BFmag`, la notation de Horner
  (2020), qui l'a introduite. Son ancien nom, `BFM`, se lisait avec sa
  méthode comme le débit de base mensuel (`BFM-Wal` : `BF`, `M`, `-Wal`),
  qui garde cette écriture.

## Les places, les paramètres et les intermédiaires

Une fiche prend des séries de base, avec un rôle au besoin, et des
paramètres, et décrit toute sa procédure jusqu'à ses sorties
(`dev/decisions.md`). Elle ne prend jamais une variable qu'une autre
fiche produit.

- **Un rôle dit la place d'une série dans la formule** : `QJ_obs` et
  `QJ_sim` dans les critères de performance, qui comparent une
  simulation à des observations. L'origine réelle des données est de la
  procédure. `_lim` est un seuil fourni en colonne (`Q_lim`).
- **Les paramètres** sont fournis par l'appel en colonnes constantes :
  `S`, la surface du bassin, et les dates de période (`ref_start`,
  `ref_end`, `period_start`, `period_end`, `horizon_start`,
  `horizon_end`), que l'extraction confie à stase.
- **Une colonne intermédiaire porte le nom grammatical de ce qu'elle
  est** : `QM` dans `QMNA`, `Q10J` dans `Q10JNA`, `max-Q10JNA` pour le
  seuil de `LF`, `Q99p` pour celui de `fQA_gtQ99p`. Ou un nom local, que
  la grammaire refuse de lire (`lowLim` dans `dtFlood-Wal`, `Qlim`,
  `BiasA`). Jamais un nom grammatical pour autre chose.
- Un intermédiaire ne porte le rôle de sa place que si la fiche a deux
  places de la même grandeur : `RA_obs` dans `CR`, qui prend `RJ_obs` et
  `RJ_sim`, mais `iRA` dans `RAT-R`, qui ne prend que `RJ_obs`.

## Le nom dans la fiche

Ce qui suit s'applique avec le renommage
(`dev/plans/2026-12-08_nomenclature-application.md`, étapes B2 à B5).

- **Le nom s'écrit une fois**, dans `meta.global.variable`, à côté de
  `input_vars` : la signature de la procédure, ce qu'elle prend et ce
  qu'elle donne, neutre et non traduite. `meta.global` vient juste sous
  `id`. Le nom reste déclaré et ne se déduit pas du `process` : il
  énumère les sorties d'un éclatement, fixe l'ordre des listes par
  variable, et le confronter aux colonnes produites est un contrôle.
- **La notation d'affichage**, `alt_variable`, s'écrit dans `meta.en` et
  `meta.fr`, comme `name`, et le thésaurus la publie en `skos:altLabel`.
  Un code qui vaut dans les deux langues s'y écrit deux fois (`VCN10`,
  `BFI`, `Q90`), un usage propre à une langue y trouve sa place (`CDC`
  et `FDC`). Rien n'est obligatoire : le nom s'affiche en l'absence de
  notation. Ce n'est jamais un identifiant, espaces et accents y sont
  permis. Le linter refuse une notation égale au nom d'une autre
  variable, qui referait le faux ami `QJ`, ou au nom de sa propre
  variable, qui ne dirait rien de plus.
- **L'identifiant d'une fiche** est le nom de ce qu'elle produit, suivi
  de `_H` pour une fiche à horizon : sa variable, son éclatement
  (`QM_month`), son objet (`FDC`), ou sa variable principale quand son
  test l'accompagne (`alpha-QA` et `hyp-alpha-QA`). Une variable sort
  d'une seule fiche : réunir des variables revient à la classification.
- **La version d'une fiche** passe au majeur quand le nom d'une sortie
  change, même à valeurs identiques, au mineur quand seuls l'entrée et
  les intermédiaires changent de nom.

## Ce qu'une machine vérifie

1. **Chaque nom se lit**, par la grammaire ou par le registre, et un nom
   refusé l'est avec sa raison. L'analyseur est
   `scripts/nomenclature/grammar.py`, qui passera dans le paquet avec le
   renommage.
2. **Le registre ne se recouvre pas** : aucune grandeur ne s'écrit comme
   une autre suivie d'un pas de temps (l'humidité du sol `SM` se lirait
   `S` puis `M` si la surface entrait aux grandeurs), aucun indice ne se
   lit par la grammaire.
3. **Le nom s'accorde au calcul** : l'opérateur et le seuil de la
   condition, `x` et la sélection du plus long épisode, le centile et sa
   probabilité, la statistique et sa fonction, le grain et le pas de
   temps, l'intégration de la grandeur et la fonction d'agrégation
   (`scripts/nomenclature/agreement.py`).
4. **Un nom désigne un seul calcul** dans tout le corpus.
5. **Les facettes lues s'accordent avec la classification** : domaine,
   statistique, saison, forme. À écrire avec le linter.

Les phrases (`name`, `description`, `method`) restent écrites à la main.
La glose que l'analyseur tire d'un nom sert à éprouver la grammaire,
jamais à remplir une fiche.

## Les faux amis assumés

- Dans card avant le renommage, `QJ` était le régime moyen journalier et
  `QM` le régime mensuel. Ils sont désormais le débit journalier et le
  débit mensuel. `BFI-Wal`, l'indice de débit de base, se lit désormais
  comme le débit de base instantané (`fBF-Wal` est l'indice). Une table
  produite avant le renommage porte ces noms dans leur ancien sens.
- Dans card, `Tx90pA` est la valeur du centile 90 de `Tx`, quand le
  `TX90p` de l'ETCCDI est la part des jours au-dessus
  (`fTxA_gt(Tx90p_yearday)`). Les codes des autres référentiels sont des
  étiquettes, pas une grammaire.

## Ce que la grammaire ne sait pas encore écrire

- Un quantile non entier (`DCE` du Sandre), un seuil décimal
  (`0.1mm`).
- Un indice pris chaque année (`BiasA`).
- Une seconde variante d'un indice qui en a déjà une (`epsilon-R` par un
  autre estimateur que celui de Sankarasubramanian et al., 2001).
- Une réduction sur un éclatement, comme le `QME` d'Oberlin, le débit du
  mois le plus sec du régime : le registre des indices peut l'accueillir.
- Une grandeur composée (`R` moins `ETP`) demande une entrée au registre.
- Un rôle pour comparer des simulations entre elles, à nommer le jour où
  une fiche le demande.

## Les règles de rédaction des métadonnées

- **R1 : le `name` suit la hiérarchie d'Oberlin** : la grandeur, puis la
  durée ou le pas de temps, la statistique, la saison, la période de
  retour, et enfin l'opérateur que dit le préfixe. "Minimum annuel du débit moyen sur 10
  jours" (`Q10JNA`), "… de période de retour 5 ans" (`Q10JNA-5`),
  "Changement moyen de X entre l'horizon {proche|moyen|lointain} et la
  période historique" (`delta-X_H`).
- **R2 : "moyenne" sans ambiguïté.** Les séries gardent "moyen(ne)" au
  sens du pas de temps ("Débit moyen annuel"), et tout agrégat
  inter-annuel le dit ("inter-annuel(le)") : `mean-QA` est la "Moyenne
  inter-annuelle du débit annuel". Jamais "moyenne annuelle" seul pour un
  objet inter-annuel. (Arbitré le 2026-07-15.)
- **R3 : les probabilités.** Les phrases gardent l'usage hydrologique :
  `Q10p` est le "Débit journalier dépassé 90 % du temps", jamais "X années
  sur Y", qui se confondrait avec la période de retour. Une période de
  retour se dit "de période de retour k ans", et son sens (dépassement
  pour les crues, non-dépassement pour les étiages) suit la statistique
  `X` ou `N`.
- **R4 : les trois champs.** `name`, court et général ; `description`,
  ce qu'est la variable produite, seulement si le `name` ne dit pas tout,
  et pour des définitions sœurs ce qui les distingue
  (`dev/decisions.md`) ; `method`, le calcul étape par étape, toujours
  rempli. Ils ont le droit de se recouvrir (`CLAUDE.md`, "Les trois
  champs humains").
- **R5 : l'unité découle de la nature.** Une fraction ou un rapport est
  sans unité, une date en jour de l'année, une durée en jours, un volume
  en m³ ou hm³, un `delta-` relatif en %, absolu dans l'unité de la
  variable.
- **R6 : la fonction fait foi.** Les métadonnées décrivent le calcul
  réellement exécuté. Si l'intention diverge du calcul, on corrige la
  métadonnée. Changer le calcul est un acte séparé, arbitré, qui rompt
  la parité avec R (`dev/r-origin.md`).
- **R7 : l'anglais et le français en parallèle.** Les deux langues
  portent la même information, dans la même structure. Dates MM-DD en
  anglais, DD-MM en français, majuscule en début de phrase seulement.

## Ce que la grandeur autorise : `relative`

Champ de `meta.global`, une valeur par variable produite. Il répond à une
seule question : **cette grandeur admet-elle une expression relative**,
c'est-à-dire un pourcentage.

C'est une propriété de la grandeur mesurée, pas de la variable publiée ni
de la fonction qui la consomme. `delta-Q10JNA` s'affiche en pourcentage,
et son `relative: true` ne parle pas de ce pourcentage : il parle de
`Q10JNA`. Les variables dérivées héritent donc de leur base.

Le champ est un raccourci volontaire : la variable annonce ce qu'elle
permet, pour que `stase.trend`, une figure ou l'API n'aient pas à
raisonner sur l'unité chacune de leur côté. Le kwarg `relative` de la
fonction `delta` exprime la même propriété, du côté du calcul plutôt que
de la déclaration : mesuré le 2026-08-13, les deux s'accordaient déjà 77
fois sur 82, et les 5 écarts étaient des erreurs.

```
valeur  sens                                              exemples
true    la grandeur admet une expression relative         débits, volumes, écarts en %
false   non                                               dates, durées, températures, indices sans dimension
null    la question ne se pose pas, ce n'est pas une      verdict d'un test de Mann-Kendall, test de robustesse
        grandeur mesurée
```

**Il s'écrit toujours**, `true` compris, et le linter l'exige : tant que
`true` n'était qu'un défaut jamais écrit, un choix ne se distinguait pas
d'un oubli (`CLAUDE.md`, les défauts).

Deux conditions, toutes deux nécessaires pour `true`.

- **Un zéro vrai.** Une échelle d'intervalle a un zéro conventionnel : le
  jour de l'année part du 1er janvier, le °C du point de fusion de l'eau.
  Un pourcentage y est mathématiquement vide.
- **Une dépendance à la taille du bassin.** Un débit ou un volume ne se
  comparent entre le Rhône et un ruisseau qu'en relatif. Une lame d'eau
  en mm est déjà divisée par la surface, une durée en jours ne dépend pas
  du bassin : leur valeur absolue est directement comparable.

En pratique, tout ce qui se mesure en temps est `false` : un jour, une
date, une durée, un nombre d'années de dépassement, une période de
retour. Et ce qui est déjà sans dimension est `false` : élasticités,
critères de performance, indices, rapports. Une élasticité ou une pente
peut de plus être négative ou passer par zéro, et diviser par sa moyenne
ferait exploser le résultat.

L'unité détermine la propriété. La table `_UNITE_RELATIVE` de
`src/card/schema.py` la porte, et le linter refuse une fiche qui s'en
écarte. Elle ne remplace pas le champ, elle le vérifie.

## Les ancrages externes

- **Le Sandre et le SCHAPI** : leurs codes (`VCN10`, `QMNA5`, `QJ0,1`)
  sont des notations d'une variable de card, dans `alt_variable` et dans
  `src/card/alignments.yaml`. Rien ne se dérive : la correspondance
  s'écrit à la main, les deux grammaires descendant du même Oberlin et se
  ressemblant assez pour qu'une correspondance fausse passe inaperçue
  (`dev/plans/2026-08-14_thesaurus.md`).
- **L'ETCCDI, ClimPACT, DRIAS** : leurs codes (`Rx1day`, `CDD`, `R20mm`,
  `PFL90`) sont des notations, vérifiées sur leur liste avant d'entrer.
  Un indice de l'ETCCDI à centile n'est la notation que d'une variable
  qui prend son centile de la même façon.
- **L'OMM** : la statistique `N`/`X`, le BFI et ses volumes
  (WMO-No. 1029), le glossaire international d'hydrologie pour les
  `description`.
- **Le thésaurus** (`docs/card.ttl`) publie chaque variable sous son nom,
  ses notations en `skos:altLabel`, et chaque morceau du nom comme une
  facette du concept.

## Ce que la révision du 2026-12-08 remplace

Les arbitrages du 2026-07-15 qui tiennent sont repris à leur place : R2,
`R` pour les précipitations, la fraction `n/N` de `fQA_gtQ99p` (l'ancien
`fQ01A`), les listes de trois horizons, `STD_ratio`, `QR_ratio` et le
nom `Rc` réservé à un vrai coefficient de ruissellement. Ce qui ne tient
plus, et pourquoi, est dans `dev/plans/2026-12-06_nomenclature.md` :
le régime sans lettre `A` et le jeton `D` de la médiane, le sigle `QJCd`,
`VC` et le sens hydrologique des quantiles, les codes internationaux
gardés comme noms, et les fiches qui regroupent des variables distinctes
(`allLF`, `RA_all`), retirées le 2026-12-08.
