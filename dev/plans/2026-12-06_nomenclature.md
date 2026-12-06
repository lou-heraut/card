> **Statut : en cours, ouvert le 2026-12-06.** Fixer une fois pour toutes
> les règles qui nomment une variable de card, avant que les adresses du
> thésaurus ne figent les noms : `dev/plans/2026-12-06_stable-identifiers.md`
> attend ce plan. La direction est validée par Lou le 2026-12-06
> (`dev/decisions.md`, "La nomenclature d'abord"). Les règles elles-mêmes
> restent à proposer et à valider. La norme en vigueur reste
> `dev/nomenclature.md` jusqu'à sa révision. Ce fichier reste en place une
> fois terminé, avec son état ici.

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
vérifier, pas à présumer.

## Ce qui est décidé

- Une seule famille de variables (`dev/decisions.md`). Séries de base et
  valeurs calculées se nomment par la même grammaire.
- Les séries de base prennent leur sigle dans la grammaire : `QJ` pour le
  débit journalier.
- Les régimes qui occupent ces sigles changent de nom.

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
- **Les sigles internationaux** gardés tels quels (ETCCDI).

## La méthode

1. [ ] **Un inventaire mécanique** : chaque variable et chaque colonne
   intermédiaire du corpus, lue dans la grammaire, avec ses collisions et
   ses exceptions. Un script, pas une lecture à la main. Cette étape se
   fait en autonomie (Lou, 2026-12-06), et son résultat est un état des
   lieux daté dans `dev/audits/`. Rien n'est renommé avant l'étape 3.
2. [ ] **Les règles proposées**, peu nombreuses et écrites pour durer,
   avec pour chaque cas litigieux deux ou trois options et une
   recommandation. Validation par Lou.
3. [ ] **La table de renommage** qui en découle, présentée en entier, avec
   un niveau de confiance par ligne. Validation par Lou.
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

## Ce que la famille unique permettra ensuite

Repartir d'une variable intermédiaire déjà calculée, par exemple
`QMNA-5` depuis une table de `QMNA` sans repasser par le débit
journalier. Noté dans `ROADMAP.md`, hors de ce plan, parce que ce plan en
pose seulement la condition : des intermédiaires qui portent le nom de la
variable qu'ils sont.
