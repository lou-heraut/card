> **Statut : état des lieux daté, figé.** Chaque sortie du corpus
> confrontée à son calcul réel, au nom que lui donne la nomenclature en
> cours (`dev/plans/2026-12-06_nomenclature.md`) et à ce que disent ses
> `name`, `description` et `method`. Rien n'est corrigé ici. Ce que ces
> constats appellent part dans `ROADMAP.md`, ou dans la table de
> renommage du plan de nomenclature.

# Les noms et les calculs du corpus (2026-12-08)

## Comment c'est mesuré

Demandé par Lou le 2026-12-08 : des fiches qui font réellement ce que dit
la nomenclature. Pour chacune des 226 fiches, la chaîne de chaque sortie
est remontée jusqu'aux entrées par `card.method.columns_and_entries`,
comme le fait `scripts/nomenclature/inventory.py`, puis lue à côté de son
nom, de ses trois champs humains et du code des fonctions
(`src/card/functions/`). Les fonctions dont la lecture laissait un doute
ont été appelées sur des séries synthétiques. Le script de lecture n'est
pas gardé, la chaîne se reconstruit par l'inventaire.

## Ce qui est juste

L'essentiel du corpus. Les débits moyens et extrêmes (`QA`, `QMNA`,
`QNA`, `VCN`, `VCX`, `QJXA`), leurs dates (`nanargmin`, `nanargmax`), les
débits classés (`exceedance_quantile` rend `quantile(Q, 1 − p)`, le débit
dépassé p du temps), les niveaux et périodes de retour, les tendances,
les changements `delta-`, les régimes, les cumuls de pluie et d'ETP, les
nombres de jours de pluie (`≥`, comme l'écrit leur `method`), les plus
longues suites sèches et humides (`< 1 mm`, `≥ 1 mm`), les maxima de
pluie, les températures, le `BFI` (somme du débit de base sur somme du
débit, sur la chronique), les critères de performance (le `KGE` est celui
de Gupta et al., 2009, dont `STD_ratio` est la composante α). Le calcul
de `vBF` est juste, vérifié contre l'OMM (plan de nomenclature, "Ce qui
est décidé"). Celui de `vLF` est déjà relevé et sa correction décidée
(`ROADMAP.md`).

## Un défaut de calcul : les dates du débit de base devant une lacune

`snowmelt_timing` et `snowmelt_duration` (`src/card/functions/baseflow.py`)
cumulent le débit de base par `np.cumsum`. Le débit de base vaut NaN les
jours où le débit manque (`_bfs_wallingford`), et un cumul qui rencontre
un NaN vaut NaN jusqu'à la fin de l'année. La part écoulée est alors
rapportée au cumul d'avant la première lacune, et les dates se calculent
sur ce morceau d'année.

Mesuré sur une année synthétique (un sinus et un bruit gamma, 365 jours),
dates des parts 10, 50 et 90 % :

```
sans lacune                   59   156   260
un jour manquant, le 100e     21    65    93
un jour manquant, le 300e     57   151   244
```

Les fiches admettent 3 % de jours manquants par année (`max_na_pct: 3`),
soit jusqu'à dix jours. Douze fiches sont touchées : `startBF`,
`centerBF`, `endBF`, `dtBF`, leurs `median-` et leurs `delta-`. Le paquet
R fait la même chose (`compute_tVolSnowmelt`, `cumsum(BF)`,
`../CARD-R/R/baseflow.R`), si bien que la référence croisée ne le voit
pas. La correction tient en une ligne, un cumul qui ignore les lacunes
(`np.nancumsum`), comme `snowmelt_volume` le fait déjà par `np.nansum`.
Les sorties changent pour les années à lacune : version majeure des
douze fiches, parité avec R rompue et consignée.

## Trois fonctions dont le nom ne dit pas le calcul

- **`snowmelt_volume`, `snowmelt_timing`, `snowmelt_duration`** viennent
  du paquet R, "assuming baseflow represents snowmelt contributions to
  streamflow" (`../CARD-R/R/baseflow.R`). Elles calculent le volume
  annuel du débit de base et les dates où une part de ce volume est
  écoulée, sans rien qui tienne à la neige. Les fiches ne parlent plus de
  neige, et la nomenclature les nomme `vBFA-Wal`, `tBFA-Wal_50p`,
  `dtBFA-Wal_10p90p`. Une forme générale, la date où une part du volume
  annuel d'une série est écoulée, appliquée au débit de base séparé avant
  sur toute la chronique, donnerait aussi la date du demi-écoulement du
  débit (`tQA_50p`, le `hfd_mean` de CAMELS) et suivrait l'OMM
  (`ROADMAP.md`, "La séparation du débit de base"). Ses valeurs
  changeraient aux bords de l'année, ce que cette section de la feuille
  de route demande de mesurer d'abord.
- **`runoff_coefficient`** rend `sum(Q) / sum(R)`, en m³·s⁻¹·mm⁻¹. La
  fiche `QR_ratio` dit que ce n'est pas le coefficient de ruissellement,
  et la norme réserve `Rc` au vrai coefficient
  (`dev/nomenclature.md`, §9, point 8). Le nom de la fonction dit le
  contraire de sa fiche.
- **`deficit_volume`** additionne le débit écoulé pendant l'épisode. Déjà
  relevé, la correction du calcul est décidée (`ROADMAP.md`).

## Des `method` et des libellés qui taisent une part du calcul

- **`dtFlood`**, `median-dtFlood`, `delta-dtFlood_H`. La `method` dit
  "nombre de jours où dQ dépasse lowLim", la description "le nombre de
  jours où Qr est supérieur au maxima annuel divisé par 2". La fonction
  mesure la longueur de l'épisode continu où le débit rapide reste
  supérieur ou égal à la moitié de son maximum annuel, et qui contient ce
  maximum (`apply_threshold`, `where: ">="`, `select` égal au maximum).
  Ni l'épisode continu ni le maximum qu'il contient ne sont dits, et
  "dépasse" se lit strict.
- **Les 32 fiches de l'épisode `LF`**, celles de `vLF` comprises, disent
  "la plus longue période sous upLim", pour une condition `<=`. L'écart compte. L'année dont le
  `VCN10` est le maximum, `VC10` atteint le seuil exactement le jour de
  son minimum : l'épisode y dure 1 jour avec `<=`, et n'existe pas avec
  `<` (mesuré sur une chronique synthétique de cinq ans).
- **`fQ01A`, `fQ05A`, `fQ10A` et leurs `delta-`** disent "par le nombre
  de jours dans l'année". `exceedance_frequency` divise par le nombre de
  jours observés, ce que sa docstring écrit.
- **`n-QJXA-10_H`** dit "au dessus du QJXA-10" pour une condition `>=`.
- **`median-vBF`** s'appelle "volume annuel généré par les écoulements
  lents", quand `vBF` et `delta-vBF_H` disent "par le débit de base".
- **`delta-QA_H`** et **`delta-QNA_summer_H`** écrivent "entre la période
  historique et l'horizon", les autres `delta-` "entre l'horizon … et la
  période historique".
- **`TSA_season`** s'appelle "Températures hivernales annuelles", ses
  voisines "Moyenne des … journaliers de chaque hiver".
- **`mean-QSA_season`** dit "débits moyens journaliers d'hiver" pour la
  moyenne inter-annuelle du débit moyen de l'hiver.

## Les identifiants des fiches à plusieurs variables

Neuf fiches portent un identifiant qui n'est le nom d'aucune variable :
`allLF`, `allLF_summer`, `allLF_winter`, `median-allLF`, les trois
`delta-allLF…_H`, `RA_all`, `RA_ratio`. `all` est devant dans une
famille, derrière dans l'autre. La nomenclature ne dit rien des
identifiants de fiche, sauf `_H`. Les variables de `RA_all`, `allLF`,
`allLF_summer`, `allLF_winter`, `median-allLF` et `delta-allLF_H` ont
aussi chacune leur fiche. Celles de
`RA_ratio` (`Rl_ratio`, `Rs_ratio`) et les dix de `delta-allLF_summer_H`
et `delta-allLF_winter_H` n'existent nulle part ailleurs. `FDC` produit
deux colonnes d'un même objet, la courbe, et la norme lui garde un nom
unique (`dev/nomenclature.md`, §9, point 7).

## Des écarts de procédure à écrire à côté des notations

Les codes établis deviennent des notations des concepts de card (plan de
nomenclature, "Ce qui est décidé"). Trois écarts de procédure changent
des valeurs sans changer le nom :

- **`CDD` et `CWD`.** card coupe les épisodes au début de son année (le
  1er septembre par défaut). climdex.pcic laisse par défaut une suite
  continuer d'une année sur l'autre (`spells.can.span.years = TRUE`),
  comme fclimdex. Une suite sèche d'été qui passe le 1er septembre est
  coupée en deux chez card.
- **`Rx5day`.** Cumul sur les cinq jours qui finissent au jour k à
  l'ETCCDI, centré chez card (prise de recul, point a des 27 indices).
- **Les centiles** de pluie et de température, pris sur les seuls jours
  humides ou sur le jour calendaire à l'ETCCDI, sur tous les jours chez
  DRIAS et chez card (prise de recul, "DRIAS, lu en entier").
