> **Statut : repères en vigueur.** Les choix du dépôt qui ne se
> déduisent ni du code ni d'une norme, chacun avec sa date et sa raison :
> on les suit tant qu'ils servent, et leur raison dit quand l'un d'eux ne
> tient plus. Les règles de nommage et de classification ont leurs normes
> (`dev/nomenclature.md`, `dev/topics.md`), les divergences avec le R
> leur fichier (`dev/r-origin.md`), et les consignes de travail le
> `CLAUDE.md`. Créé le 2026-11-06.

# Décisions de card

## Les principes documentaires (arbitrés le 2026-07-22)

Repris de la procédure de ménage de juillet
(`dev/plans/2026-07-21_cleanup.md`) à sa retraite, parce qu'ils valent
au-delà d'elle et pour les quatre dépôts de l'écosystème.

1. **Une VALEUR, un seul endroit.** Un nombre, un décompte, une
   affirmation vérifiable : les autres fichiers RENVOIENT, ne recopient
   pas, sinon l'un des deux finira faux. En revanche un **rappel de
   procédure** gagne à être répété là où on travaille : il ne peut pas
   mentir, et sa redondance est précisément ce qui évite l'oubli. Doubler
   une consigne, oui ; doubler un numéro de version, jamais.
2. **Git ne suffit pas.** Arbitré après s'être fait piéger sur la
   divergence de rolling, retrouvée à la main faute d'être écrite quelque
   part. Un document terminé reste en place avec un bandeau de statut, il
   ne se supprime pas, et chaque paquet tient un `CHANGELOG.md` qui dit ce
   qui a changé, quand, et où lire le détail. Depuis le 2026-11-06, la
   date dans le nom range les plans terminés : il n'y a plus de dossier
   d'archive.
3. **Pas de nom maison.** On utilise les noms attendus d'un dépôt
   (README, LICENSE, AUTHORS, CHANGELOG, CITATION.cff, ROADMAP) plutôt
   que d'inventer HISTORIQUE ou JOURNAL, qui obligent à deviner. Un
   bandeau de statut en tête de chaque document dit son rôle et sa
   validité.
4. **Sobre et exécuté.** Un README d'usage suit le parcours « pourquoi,
   quoi, comment », et chaque exemple y a été EXÉCUTÉ, jamais seulement
   écrit (Python puis R en parallèle quand les deux existent).

Deux règles de méthode, nées de la même campagne :

- **Aucune valeur dérivée dans un tableau d'inventaire.** Constaté le
  2026-08-04 : une colonne « lignes » avait dérivé sur chacune de ses
  lignes en deux semaines. `wc -l` la donne quand elle sert.
- **Trois questions tranchent une redondance supposée** : qui DÉFINIT
  cette information ? qui la RECOPIE ? est-elle encore VRAIE ? Et toute
  trouvaille se vérifie dans le code avant d'être écrite : une redondance
  supposée est souvent la même chose dite à deux niveaux de détail.

## La forme générique des fiches à placeholder est voulue (2026-07-21)

Précisé par l'utilisateur. La forme PAR DÉFAUT d'une fiche à suffixe
(placeholders résolus par `suffix_default`) est voulue générique : c'est
la métadonnée publique qu'exporte `card.extract(metadata_only=True)`, une
fiche volontairement non spécifique. Le mécanisme de suffixe est
précisément ce qui CLARIFIE les placeholders avec le contexte, quand
l'appelant fournit ses données de paramétrage externes. « target
horizon » par défaut n'est donc PAS un bug, c'est la forme générique
assumée.

Le travail n'est pas de figer du contexte dans la fiche, mais de
VÉRIFIER la cohérence : que chaque `{suffix.X}` forme une phrase lisible
en anglais et en français, en générique comme avec des enregistrements
riches. Mesuré le 2026-07-21 sur `delta-QA_H` et sur toutes les fiches à
placeholder : aucune accolade résiduelle, aucun mot double. Un
`suffixes:` par défaut ne se déciderait que si des exemples rendus
montraient le générique incohérent, pas par principe.

## Une fiche n'est silencieuse nulle part où ça a un sens (2026-08-13)

La règle d'écriture est dans le `CLAUDE.md` (quatre champs s'écrivent
toujours, un seuil délibérément absent s'écrit `null`). Ce qui l'a fait
naître :

Ce que le silence a coûté, deux fois : une ligne perdue dans la fiche R
de `RMAs_month` a fait annoncer douze variables comme relatives, seules
de leur famille ; et `dtFlood` calculait son maximum annuel sur une
année même privée de la moitié de ses jours, quand la fiche jumelle
`dtLF` écartait la même année. Les deux corrigés le 2026-08-13, et
aucun n'était visible fiche par fiche.

## Qui est auteur, qui contribue, et ce que dit un en-tête (2026-11-06)

Décidé avec l'utilisateur pour les quatre dépôts (card, stase, card4r,
card-api), après avoir trouvé six auteurs déclarés ici, trois sur PyPI
pour stase, et des listes différentes d'un fichier à l'autre.

- **Un seul auteur, Louis Héraut**, partout où un auteur se déclare :
  `pyproject.toml` (ce qu'affiche PyPI), `CITATION.cff`, `codemeta.json`,
  la référence à citer du README. Les idées et le code sont les siens, en
  R comme en Python. Claude n'est pas déclaré auteur, selon l'usage (un
  auteur répond de son travail) ; les commits portent sa participation.
- **Les contributeurs sont nommés avec leur rôle** dans `AUTHORS`, et
  repris dans le champ `contributor` de `codemeta.json`. `CITATION.cff`,
  qui n'a pas ce champ, cite le paquet R d'origine en `references`.
- **Une mention de copyright en tête de fichier désigne qui a écrit du
  code**, pas qui a aidé à le penser : le droit d'auteur protège ce qui
  est écrit, pas les idées. L'aide à la conception par la discussion se
  crédite dans `AUTHORS`. Les mentions de ceux qui ont écrit du code,
  même en R avant le portage, restent : la licence GPL oblige à les
  garder. La forme exacte attendue par INRAE, titulaire probable des
  droits patrimoniaux, reste à vérifier auprès de son service de
  valorisation.
- Les rôles, relevés dans les en-têtes des paquets R d'origine et
  confirmés par l'utilisateur : Benjamin Renard (partie statistique
  d'EXstat) et Valentin Mansanarez (mise en forme du code R d'EXstat)
  pour stase ; Ivan Horner (2020) et Léonard Santos (2021), fonctions R
  portées dans `card.functions`, et David Dorchies, code R de CARD (2022,
  2025) et signalements, pour card ; Jean-Philippe Vidal, Éric Sauquet,
  David Dorchies et Nathan Pellerin pour la conception, par la
  discussion.


## Le thésaurus a ses propres adresses (2026-12-06)

Décidé avec Lou le 2026-12-06, à la demande du lab
(`dev/messages/2026-12-06_card-api-lab.md`). Les modules `get-data-*`
publieront des observations dont la grandeur est nommée par un concept
de card, et ils ne peuvent pas citer une adresse qui changera. Jusque-là,
la base d'adresses attendait une réponse de Theia/OZCAR à un courriel
jamais parti. La mise en œuvre est suivie dans
`dev/plans/2026-12-06_stable-identifiers.md`, et attend la nomenclature
(dernier point de cette liste). Revu le même jour : une première version
séparait les entrées des variables, abandonnée pour une seule famille.

- **card a sa propre base, `https://w3id.org/card/`**, et s'aligne sur
  Theia/OZCAR, CF ou d'autres sans en dépendre. w3id est un service de
  redirection tenu par un groupe communautaire du W3C. Le nom reste, et
  l'hébergement se change en modifiant une redirection. I-ADOPT et
  Theia/OZCAR y ont leurs adresses. Un domaine d'établissement suit au
  contraire les réorganisations. Mesuré le 2026-12-06, `www.irstea.fr`
  répond avec un certificat invalide et `irstea.fr` ne se résout plus.
- **Seules les adresses qui finissent par un nom choisi sont garanties.**
  Ce sont `variable/`, `card/`, les facettes de `topics.yaml`,
  `constraint/`, `constraint-family/`, `unit/`, `notation/` et
  `scheme/`, ainsi que `period/` et `measure/`, qui se déduisent toujours
  de la même façon de leurs paramètres. Pas `array/`, dont la clé est
  fabriquée depuis le classement des membres, et qui disparaît quand un
  tableau tombe à un membre. Personne n'indexe une donnée avec un tableau
  (`dev/plans/2026-08-14_thesaurus.md`).
- **Une seule famille de variables.** Tout ce qui est une grandeur, série
  mesurée ou valeur calculée, est une `variable/`. Une fiche dit quelles
  variables elle prend et lesquelles elle produit, et une donnée cite une
  variable. Être une entrée est un rôle, pas une nature : le débit
  journalier est produit par une station ou un modèle, QMNA est produit
  par une fiche et pris par `delta-QMNA_H` (Lou, 2026-12-06). Observé ou
  simulé est aussi un rôle, dans une comparaison : la même série FYRE
  nourrit QMNA et sert de série évaluée pour KGE, et quand on compare deux
  modèles, l'un des deux sert de référence sans être observé. Ces rôles
  (`Q_obs`, `Q_sim`) et les paramètres (`Q_lim`, `S`) sont des noms de
  place dans une fiche, et la procédure porte l'origine dans le format
  long du lab.
- **L'ETP est une seule variable, la formule est la procédure.**
  Penman-Monteith FAO-56 chez SAFRAN (README de safran-fairy), Oudin ou
  une autre ailleurs. `RAT_ET0` prend cette série, qui est celle qu'on y
  a toujours mise. Deux variables auraient réservé la série de SAFRAN à
  une seule fiche. L'évapotranspiration réelle d'un modèle, celle
  d'ORCHIDEE par exemple, serait une autre variable, à ajouter le jour
  où une fiche l'emploie.
- **Le thésaurus ne publie que les variables qu'une fiche prend ou
  produit.** C'est la limite posée avec le lab. `S` attend la fiche `Rc`.
  Ajouter une adresse ne coûte rien, en retirer une coûte toujours.
- **Une adresse publiée ne disparaît jamais, et son sens peut changer.**
  Un nom retiré reste, déprécié, avec un renvoi vers son remplaçant. Un
  nom qui change de sens garde son adresse et porte une note
  d'historique (`skos:historyNote`, que le SKOS Primer du W3C, section
  2.4, prévoit pour cela). Les deux se tirent d'une liste lisible par une
  machine. Un test compare chaque génération au `card.ttl` committé et
  refuse une adresse qui disparaît sans figurer dans la liste. Une donnée
  cite l'adresse avec la version de card, qui dit quel sens elle avait.
  Le sens peut changer parce que l'adresse finit par un nom lisible, et
  qu'un nom lisible suit ce qu'on comprend de la variable (Lou,
  2026-12-07).
- **Aucune version dans une adresse.** `variable/QMNA` désigne la
  définition à travers ses versions, et le SWHID de la fiche désigne le
  texte exact. C'était déjà écrit en août
  (`dev/plans/2026-08-11_site-skos.md`, "Pièges à ne pas rencontrer en
  codant"), et c'est la règle générale des identifiants pérennes.
- **Fixer les adresses ne demande pas toute la relecture.** Seuls les
  libellés des grandeurs que les données citeront ont été relus, le
  2026-12-06. La relecture complète, lot 4 de
  `dev/plans/2026-08-14_self-sufficiency.md`, accompagne l'annonce du
  vocabulaire (site, dépôt sur un Skosmos, courriel à Theia), pas
  l'existence des adresses.
- **La nomenclature d'abord.** Les noms se règlent avant les adresses,
  tant qu'en changer ne coûte rien. Les séries de base prennent leur sigle dans la grammaire
  d'Oberlin : le débit journalier est `QJ`, comme dans `QJXA` et chez le
  SCHAPI, et non plus `Q`. Les régimes qui occupent ces sigles (`QJ`,
  `QM` et leur famille) changent de nom. Les règles, et ce qu'elles
  doivent prévoir, se fixent dans `dev/plans/2026-12-06_nomenclature.md`.
  Validé par Lou le 2026-12-06, qui veut une solution une fois pour
  toutes : la question revient sans cesse, et elle bloque le lab et les
  services.

## Les fenêtres `_summer` et `_winter` se chevauchent exprès (2026-12-07)

`_summer` va du 1er mai au 30 novembre, `_winter` du 1er novembre au 30
avril : novembre est dans les deux. Ce n'est pas une erreur à corriger
(Lou, 2026-12-07). Ces fenêtres, héritées du paquet R, ne découpent pas
l'année : elles cherchent les deux étiages, estival et hivernal, tels que
les conçoit le référent scientifique, et le chevauchement permet de les
croiser. C'est pourquoi elles portent un nom et non leurs mois
(`dev/plans/2026-12-06_nomenclature.md`, "Deux sortes de fenêtres").
Changer leurs dates changerait les valeurs de toutes les fiches de
basses eaux qui les emploient, et la raison d'être des fenêtres.

## La description guide le choix entre des définitions sœurs (2026-12-08)

Quand une notion a plusieurs définitions dans le corpus (les versions du
KGE, les méthodes du débit de base `-Wal` et `-LH`, les variantes de
l'étiage `LF`), la description de chacune dit ce qui la distingue des
autres, à quoi elle sert, ses forces et ses limites, et laquelle fait
référence, chaque affirmation avec sa source (Lou, 2026-12-08). Le but
de la description est de guider l'utilisateur vers le meilleur choix, pas
seulement de dire ce qu'est la variable. Aucun champ nouveau : un champ
"usage" serait vide pour presque toutes les fiches, et la description a
déjà ce rôle pour les lecteurs (`CLAUDE.md`, "Les trois champs
humains"). Une fiche sans sœur garde la règle d'avant : une description
seulement si le `name` ne dit pas tout.

## Une fiche décrit toute sa procédure (2026-12-08)

Une fiche part des séries de base, avec un rôle au besoin (`QJ_obs`), et
des paramètres, et décrit chaque étape jusqu'à ses sorties : une
procédure unique, complète et sans ambiguïté (Lou, 2026-12-08). Elle ne
prend jamais en entrée une variable qu'une autre fiche produit. Son
identifiant Software Heritage désigne ainsi toute la définition, et sa
version bouge quand ses sorties changent.

Le prix est connu et accepté. Mesuré le 2026-12-08, 91 fiches sur 226
recopient à l'identique la chaîne d'une autre avant leur dernière étape
(55 `delta-`, 15 `median-`, 8 `mean-`…). Composer les fiches,
`delta-QMNA_H` prenant `QMNA` en entrée, supprimerait ces copies, mais
une fiche ne dirait plus seule ce qu'elle calcule, sa version ne
suivrait plus un changement de la fiche dont elle part, et la figure
comme le `method` devraient en lire deux. Éviter de recalculer est
l'affaire du moteur, pas des fiches (`ROADMAP.md`, "Ne rien calculer
deux fois"). Le linter le garde : une entrée doit figurer
au registre (`inputs.yaml`, puis `nomenclature.yaml`,
`dev/plans/2026-12-06_nomenclature.md`).

C'est un repère et non une règle définitive (Lou). Il tient tant
qu'aucun besoin ne demande qu'une fiche parte d'une autre. Si un tel
besoin vient, le peser contre ce que la dépendance entre fiches coûte à
la traçabilité, et redire ici ce qui a été choisi.

## Une variable sort d'une seule fiche (2026-12-08)

Les fiches qui regroupaient des variables (`allLF`, `RA_all`…)
existaient pour calculer une fois des étapes communes. Elles faisaient
sortir des variables de deux fiches, et le corpus avait dérivé : deux
libellés pour une variable, deux classements pour `RAs`, deux variables
publiées comme des dates. Lou les a retirées le 2026-12-08
(`dev/plans/2026-12-06_nomenclature.md`, point 12) : une variable a une
fiche, donc une définition, un libellé et une version. Réunir des
variables revient à la classification, et ne plus calculer deux fois
les mêmes étapes revient au moteur (`ROADMAP.md`, "Ne rien calculer
deux fois"). Le linter le garde (`_check_une_fiche_par_variable`,
`src/card/schema.py`). Une fiche garde plusieurs sorties quand elles
forment un seul objet (`FDC`), un éclatement (`QMA_month`), ou une
variable et son test (`alpha-QA`).

## Une durée sans événement vaut 0, une date reste une lacune (2026-12-08)

Quand aucun jour d'une case ne passe le seuil, un nombre de jours ou la
longueur d'une suite vaut 0 si la case a des données, et une lacune
sinon. Une date n'existe pas et reste une lacune (Lou, 2026-12-08). Une
année complète sans jour de 50 mm compte 0 jour : la rendre comme une
lacune faisait porter moyennes et tendances sur les seules années qui ont
un épisode. C'est la pratique des indices climatiques : climdex.pcic,
qui calcule ceux de l'ETCCDI, et xclim rendent 0
(`dev/plans/2026-12-08_nomenclature-application.md`, journal). Le
seuil de lacunes de la fiche joue le rôle de leur masque. Toute
fonction nouvelle qui compte des jours ou des épisodes suit la même
règle. `deficit_volume` rend encore une lacune sans épisode, ce qui
n'arrive dans aucune fiche aujourd'hui : un volume de déficit sans
épisode vaut aussi 0, à corriger le jour où une fiche y arrive.


## Une fiche ne rend que ce qu'elle déclare (2026-12-14)

La table de sortie d'une fiche porte l'identifiant, la date et les
variables que déclare son `meta`, rien de plus. `BFJ-LH` recopiait chaque
colonne passée à `extract`, parce que sa dernière étape gardait tout le
tableau d'entrée (`keep: all`). Le réglage venait du paquet R, qui
perdait la date d'une étape sans agrégation sans lui. stase la garde
toujours. Lou se demandait si stase devait garder par défaut les colonnes
inutilisées quand le pas de temps ne change pas. Non : card-api aurait
servi `QJ` à côté du résultat comme s'il en faisait partie, et
l'empreinte d'une fiche aurait dépendu de ce que l'appelant lui donne.
Qui veut ses colonnes à côté du résultat les joint par `id` et `date`, et
`keep="all"` reste dans stase pour qui le demande. `keep: all` sur la
dernière étape d'une fiche est donc à proscrire. Le linter le refusera à
l'étape B6 de `dev/plans/2026-12-08_nomenclature-application.md`, où se
trouve aussi la mesure.
