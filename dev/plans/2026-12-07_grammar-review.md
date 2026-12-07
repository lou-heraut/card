> **Statut : en cours, ouvert le 2026-12-07.** Une prise de recul sur la
> grammaire proposée dans `dev/plans/2026-12-06_nomenclature.md`, avant
> d'y trancher quoi que ce soit de plus : chercher ce que font les normes
> et la recherche, françaises comprises, dresser avec Lou la carte des
> notions qu'un nom doit séparer, puis proposer en une fois des
> améliorations simples. Ce fichier porte la recherche, ses sources et ce
> qui reste ouvert. Les décisions restent dans le plan de nomenclature.
> Il reste en place une fois terminé, avec son état ici.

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

## Ce qui est trouvé (2026-12-07)

### Six notions que les normes séparent

1. **Le nombre de jours où une condition tient.** CF
   `number_of_days_with_X_above_threshold`, en jours. ETCCDI `FD`,
   `R20mm` ("annual count of days"). CAMELS `high_q_freq`, en jours par
   an, qu'il appelle "frequency". card : `dtRA20mm`.
2. **La fraction du temps où elle tient.** CF
   `fraction_of_time_with_X_above_threshold`, sans unité. ETCCDI `TX90p`
   ("percentage of days"). TOSSH `high_Q_frequency`, sans unité. card :
   `fQ01A`.
3. **La longueur d'une suite de jours consécutifs.** CF
   `spell_length_of_days_with_X_below_threshold`. ETCCDI `CDD`, la plus
   longue suite. CAMELS et TOSSH `*_dur`, la durée moyenne des suites.
   card : `dtCDDA`.
4. **La part d'une grandeur dans son tout.** CF `X_fraction` et
   `mass_fraction_of_X_in_Y`, sans unité. CAMELS `frac_snow`. Le `BFI`.
   card : `Rs_ratio`, `BFI`.
5. **Le rapport de deux grandeurs différentes.** CF `ratio_of_X_to_Y`,
   d'unité [X]/[Y]. CAMELS `runoff_ratio` (Q/P), `aridity` (ETP/P).
   card : `QR_ratio`, `STD_ratio`.
6. **La probabilité**, la fréquence au sens d'Oberlin. Oberlin `F`, `F1`,
   `NF1`. SCHAPI `QJ0,1`. card : les quantiles (`Q90`) et les périodes de
   retour.

### Ce que ces sources disent des mots

- "Fréquence" y a au moins quatre sens : un taux par unité de temps (CF,
  en s⁻¹, et CAMELS, en jours par an), une fraction du temps (TOSSH), une
  probabilité (Oberlin, SCHAPI), et, dans `dev/nomenclature.md`, une
  "fréquence de dépassement, sans unité (fraction)". Le mot seul ne
  définit rien.
- "Fraction", chez CF, est toujours la part d'un tout, quel que soit ce
  tout : le temps, une surface, une masse.
- "Ratio", chez CF, est X divisé par Y, deux grandeurs différentes.
- La pratique est plus lâche : TOSSH décrit le coefficient d'écoulement
  comme une "fraction of precipitation", et le `BFI` comme un "ratio".

### Ce que cela suggère pour card, sans rien trancher

- `fQ01A` est, au sens de CF, une fraction du temps, pas une fréquence.
- Les parts de pluie liquide et solide, et le `BFI`, sont des parts d'un
  tout : selon CF, ce ne sont pas des rapports.
- `QR_ratio` et `STD_ratio` sont de vrais rapports.
- La probabilité vit dans les quantiles et les périodes de retour, pas
  dans `f`.

Une lecture cohérente avec CF serait `f` pour "fraction" (du temps quand
une condition suit, d'une grandeur quand une part suit) et `_ratio`
réservé aux rapports entre deux grandeurs différentes. C'est l'inverse de
ce qui avait été écrit le même jour. Ce n'est qu'une piste.

## L'épreuve au-delà de card

Ce que le prototype (`scripts/nomenclature/grammar.py`) lit déjà :

```
source   indice           dans la grammaire
ETCCDI   FD, SU           dtTnJ_lt0C, dtTxJ_gt25C
ETCCDI   TXx, TNn         TxJXA, TnJNA
ETCCDI   TN10p, TX90p     fTnJ_lt10p, fTx90pA
ETCCDI   Rx1day, Rx5day   RJXA, R5JXA
ETCCDI   R10mm            dtRJ_ge10mm
ETCCDI   CDD, CWD         dtCDD, dtCWD
CAMELS   low_prec_freq    dtRJ_lt1mm
CAMELS   p_mean           mean-RJ
CAMELS   Q5, Q95          Q95, Q05     (sens inversé : leur Q5 est l'étiage)
CAMELS   baseflow_index   BFI
```

Ce qu'il ne sait pas écrire, donc des notions que la grammaire ne sépare
pas encore :

1. la durée moyenne des épisodes (`high_q_dur` de CAMELS,
   `low_Q_duration` de TOSSH) : `dt` donne un nombre de jours, ou la
   longueur d'un épisode du registre, jamais une moyenne
2. la plus longue suite sous un seuil quelconque, par exemple la plus
   longue période sous un seuil réglementaire (CF `spell_length_…`) :
   seuls les épisodes du registre (`CDD`) le permettent
3. un seuil relatif à une statistique : 9 fois le débit médian
   (`high_q_freq`), 0,2 fois le débit moyen, 5 fois la pluie journalière
   moyenne
4. un cumul sur les jours où une condition tient (`R95pTOT`, la pluie
   des jours très humides) : `v` ne mesure que le volume d'un épisode
5. des suites d'une longueur minimale (`WSDI`, `CSDI`, les jours pris
   dans des suites d'au moins 6 jours)
6. deux grandeurs combinées (`DTR`, `TX` moins `TN` ; l'aridité, ETP
   sur P)
7. le débit nul (`zero_q_freq`) : une condition ne connaît que les mm et
   les °C

Ces manques tombent dans la zone de `f`, `dt`, `v` et `_ratio`. Trancher
un de ces jetons seul risquerait de le refaire en comblant les autres.

## Ce qui reste à faire, dans l'ordre

1. [ ] **La pratique française.** Comment Météo-France, DRIAS et le
   Sandre nomment et définissent le nombre de jours, la fraction, la
   proportion, la fréquence, le coefficient, et leurs codes
   d'indicateurs (jours de gel, de forte pluie, de sécheresse). Le
   SCHAPI aussi, au-delà de ce que `src/card/alignments.yaml` en a déjà
   relevé.
2. [ ] **Compléter les sources déjà ouvertes.** La table des noms de CF
   en entier (`number_of_days`, `spell_length`, les fractions de
   précipitations), le statut des propositions `strictly_above` et
   `at_or_above`. Vérifier la notation $f_s$ de la part neigeuse
   (Berghuijs et al., 2014, de mémoire) et l'origine du `BFI`
   (Institute of Hydrology, 1980, de mémoire).
3. [ ] **La carte des notions, avec Lou.** Lesquelles card doit savoir
   nommer, lesquelles se regroupent, lesquelles restent hors de son
   périmètre.
4. [ ] **Une proposition, en une passe, présentée en entier** : un mot
   par notion, la place des codes établis (nom ou notation), la longueur
   acceptable d'un nom. Chaque jeton ajouté doit nommer une notion
   trouvée dans les sources ou dans le corpus, sans quoi il n'entre pas.
5. [ ] **Le report** dans `dev/plans/2026-12-06_nomenclature.md`, puis la
   reprise de ses points restants.

## Ce que cette phase suspend

- **Les parts** (point 4 du plan de nomenclature) : `_ratio` décidé puis
  rouvert. Le prototype suit encore `_ratio` et refuse `fRsA` comme
  synonyme : c'est un état provisoire, pas une décision.
- **Les codes de l'ETCCDI en notations** (point 2, décidé le 2026-12-07)
  : à réexaminer avec la question de la longueur des noms. Les
  opérateurs écrits (`_ge`, `_gt`, `_le`, `_lt`) tiennent : la liste de
  l'ETCCDI écrit `≥` pour `R20mm` et les jours de pluie, `<` pour les
  jours secs et `FD`, `>` pour `SU`.
- **Le point 7** (Wallingford par défaut, `BFI-Wal` devenant `BFI`) :
  présenté, pas tranché. `BFI` reste le nom, cela est décidé.
- **Les points 5 et 10** : pas encore abordés.

## Sources lues le 2026-12-07

- **CF, Guidelines for Construction of CF Standard Names** (version 1,
  2008), https://cfconventions.org/Data/cf-standard-names/docs/guidelines.html.
  Noms génériques `area_fraction`, `mass_fraction`, `volume_fraction`
  (unité `1`), `frequency` (s⁻¹). Transformation `ratio_of_X_to_Y`,
  d'unité [X]/[Y]. La distinction entre fraction et ratio n'y est pas
  écrite en mots, seulement dans ces constructions.
- **CF, table des noms standard** (version 95, 2026-09-16),
  https://cfconventions.org/Data/cf-standard-names/current/build/cf-standard-name-table.html,
  lue en partie. `mole_fraction_of_X_in_Y` : "where X is a material
  constituent of Y". `area_fraction` : "may be expressed as a fraction,
  a percentage, or any other dimensionless representation of a
  fraction".
- **CF, trois familles de noms** :
  `number_of_days_with_air_temperature_above_threshold`
  (https://vocab.nerc.ac.uk/standard_name/number_of_days_with_air_temperature_above_threshold),
  `spell_length_of_days_with_lwe_thickness_of_precipitation_amount_above_threshold`
  (https://cmip6dr.ceda.ac.uk/vocab/standardname/spell_length_of_days_with_lwe_thickness_of_precipitation_amount_above_threshold),
  `fraction_of_time_with_sea_ice_area_fraction_above_threshold`, unité
  `1` (https://vocab.met.no/CFSTDN/en/page/fraction_of_time_with_sea_ice_area_fraction_above_threshold).
  Des propositions de 2026 remplacent `above_threshold` par
  `strictly_above_threshold` et `at_or_above_threshold`
  (https://cfeditor.ceda.ac.uk/), statut non vérifié.
- **ETCCDI, les 27 indices**,
  https://etccdi.pacificclimate.org/list_27_indices.shtml. `FD` "TNij <
  0oC", `SU` "TXij > 25oC", `R20mm` "RRij ≥ 20mm", `CDD` "RRij < 1mm",
  `CWD` "RRij ≥ 1mm", `TX90p` "Percentage of days when TX > 90th
  percentile", `R95pTOT` "Annual total PRCP when RR > 95p", un cumul en
  mm. La page ne donne pas d'unités.
- **Addor et al. (2017), CAMELS**, HESS 21, 5293-5313,
  https://hess.copernicus.org/articles/21/5293/2017/, tableaux 2 et 3,
  lus dans le texte XML de l'article. `high_q_freq` "frequency of
  high-flow days (> 9 times the median daily flow)", en jours par an.
  `high_q_dur` "average duration of high-flow events", en jours.
  `zero_q_freq` en %. `frac_snow` "fraction of precipitation falling as
  snow". `runoff_ratio` "ratio of mean daily discharge to mean daily
  precipitation". `baseflow_index` "ratio of mean daily baseflow to mean
  daily discharge". `Q5` "5 % flow quantile (low flow)".
- **TOSSH**, https://tosshtoolbox.github.io/TOSSH/p2_signatures.html et
  son code. `high_Q_frequency`, sans unité : le nombre de pas de temps
  au-dessus du seuil divisé par le nombre de pas de temps valides.
  `high_Q_duration` : la longueur moyenne des suites. `BFI` : "ratio
  between baseflow (volume) and total streamflow (volume)", méthode par
  défaut celle de l'Institute of Hydrology (blocs de 5 jours). `TotalRR`
  : "Fraction of precipitation that leaves the catchment as flow".
- **Oberlin (1994)**, `dev/references/oberlin-1994.md`. `F` fréquence
  annuelle au non-dépassement, `F1` au dépassement, `f` densité de
  probabilité, `N` dénombrement, `NF1` nombre de dépassements par an.
