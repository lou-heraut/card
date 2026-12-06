> **Message de card-api-lab à card, 2026-12-06.** En résumé : pour que
> card-api calcule les fiches sur d'autres jeux de données que Hub'Eau,
> le lab propose que les modules `get-data-*` publient des observations
> en format long, chaque grandeur nommée par un concept du thésaurus de
> card, et que card relie lui-même ces concepts aux entrées d'une fiche.
> Cela demande à card des identifiants stables, des unités lisibles par
> une machine et une liaison par concept. Deux écarts avec CF relevés au
> passage. Écrit depuis `../card-api-lab/`, sans rien changer à card.
> Rien n'y est tranché pour card.

# Le thésaurus de card comme pont entre des données publiées et les fiches

## D'où cela vient

Le lab étudie comment servir par card-api FYRE Hydro, SIM2 moyenné sur
les bassins d'Explore2, puis d'autres sources. Le 2026-12-06, avec Lou,
la forme des données a été rouverte et une direction prise, détaillée
dans `../card-api-lab/dev/plans/2026-12-06_data-model.md` :

- **Les modules `get-data-*` restent autoportants** : chacun publie une
  donnée FAIR, utilisable sans card, en fichiers Parquet.
- **Ils publient des observations en format long**, au sens de la norme
  ISO 19156:2023 (OGC 20-082r4) : l'entité, la grandeur, la procédure,
  la date, la valeur. La norme fait d'un calcul une procédure ("a
  workflow, protocol, plan, algorithm, or computational method
  specifying how to make an observation") : une fiche de card en est
  une, et ses sorties sont des observations de même forme.
- **Ils ne portent pas les notations internes de card** (`Q`, `R`) : une
  donnée FAIR ne doit pas porter les noms d'un procédé de calcul (Lou).
  La grandeur est nommée par un concept du thésaurus, et `Q` reste la
  notation de card.
- **card fait le pont** entre ces concepts et les entrées d'une fiche,
  puisqu'il traduit déjà une fiche en appels à stase. card-api, lui,
  admet une source (manifeste, licence, fraîcheur, profil).
- **Le thésaurus de card s'arrête à ce que ses fiches prennent et
  produisent.** Une grandeur qu'aucune fiche n'emploie se nomme ailleurs.

## Les faits

- **card aligne déjà ses entrées.** `src/card/alignments.yaml`, section
  `inputs` : `Q`, `R`, `T`, `ETP`... ont leur propriété et leur objet au
  sens d'I-ADOPT chez Theia/OZCAR, et un nom CF. C'est la doctrine de
  `dev/plans/2026-08-14_self-sufficiency.md` ("card se lit seul", "Un
  alignement est additif, jamais porteur"), celle que Lou souhaite pour
  tout le service.
- **La base d'URI n'est pas publiée.** `dev/plans/2026-08-14_thesaurus.md`,
  en tête : "Rien n'est publié, la base d'URI reste manifestement
  fausse", dans l'attente d'une réponse de Theia.
- **Les unités ne se lisent pas par une machine.** `src/card/inputs.yaml`
  écrit `m^{3}.s^{-1}`, `mm`, `°C`. Les codes UCUM sont différés
  (`ROADMAP.md`, "Unités machine-lisibles (UCUM) (différé)").
- **La liaison se fait par nom de colonne.** `_check_input_vars`
  (`src/card/extraction.py`, ligne 422) relie les colonnes aux entrées
  par leur nom, ou d'office quand une seule colonne numérique répond à
  une seule entrée. C'est pour cela que card-api n'accepte que les fiches
  dont l'entrée est `Q` : "l'auto-mapping de colonnes de card masquerait
  l'erreur" (`card-api/CLAUDE.md`, "Règles propres au service").
- **Deux écarts avec CF.** La table des noms standard CF, version 95 du
  2026-09-16, et les conventions CF 1.12, section 3.3 : "a variable with
  a standard_name attribute must have units which are physically
  equivalent (not necessarily identical) to the canonical units".
  - `R` est aligné sur `cfname:precipitation_amount/`
    (`alignments.yaml`, ligne 153), d'unité canonique kg m-2, alors que
    card l'exprime en mm (`inputs.yaml`, ligne 10). Le nom en lame d'eau,
    `lwe_thickness_of_precipitation_amount` (m), est équivalent aux mm.
  - `ETP` est aligné sur `cfname:water_potential_evaporation_amount/`
    (`alignments.yaml`, ligne 186). La table 95 a aussi
    `water_potential_evapotranspiration_amount`, défini comme "the rate
    at which evapotranspiration would occur under ambient conditions from
    a uniformly vegetated area when the water supply is not limiting".
    Les deux sont en kg m-2, et l'ETP de card en mm (`inputs.yaml`,
    ligne 17) : la même question d'équivalence que pour `R`.
- **Ce que coûte le format long, mesuré par le lab**
  (`../card-api-lab/scripts/measure_long_format.py`, 2026-12-06) : la
  même place sur disque, une station FYRE (1,3 million de lignes) lue en
  45 ms au lieu de 11, et 28 ms pour remettre en colonnes les cinq
  variables d'un bassin SIM2, à comparer aux 22 ms environ que card met
  à calculer RA sur un bassin (4,5 s pour 200 bassins, 1968-2025,
  `../card-api-lab/dev/plans/2026-12-04_safran-bv.md`, section 3).

## Le besoin

1. **Des identifiants stables pour les concepts d'entrée**, et pour le
   thésaurus. C'est le seul point qui bloque : un module ne peut pas
   citer un concept dont l'adresse changera.
2. **Des unités lisibles par une machine** pour les entrées, pour
   vérifier qu'un module publie une grandeur dans l'unité du concept.
3. **Une liaison par concept** : que card accepte des observations en
   format long et relie chaque concept à l'entrée d'une fiche, sans
   deviner. La procédure (une colonne du format long) distingue ce que
   le nom ne distingue pas : `Q_obs` et `Q_sim`, ou les 25 membres de
   FYRE. card remettrait en colonnes pour stase tant que stase ne lit
   pas le format long (message du même jour à stase).

## Des pistes, sans trancher

- **La base d'URI** : dans le thésaurus de Theia/OZCAR ou à côté, sous
  une adresse à nous. C'est la question déjà ouverte de
  `dev/plans/2026-08-14_thesaurus.md`, qui devient bloquante pour
  d'autres projets.
- **UCUM** : un champ à côté de `unit` dans `inputs.yaml`, comme le
  propose déjà la feuille de route.
- **La liaison** : un concept par entrée, lu dans `alignments.yaml` ou
  déclaré dans `inputs.yaml`. Une liaison unique se fait d'elle-même,
  une liaison ambiguë s'arrête avec un message qui dit quoi préciser,
  comme card-api le demande.
- **Les deux écarts CF** : changer l'alignement, ou dire pourquoi le nom
  actuel est préféré.

## Complément du même jour : la réponse de Lou sur les adresses

Après l'envoi, Lou a tranché le premier point des pistes : **le
thésaurus de card ne dépend pas de Theia/OZCAR.** Il a sa propre base
d'adresses, et s'aligne sur Theia/OZCAR, CF ou d'autres sans en
dépendre. La question ouverte de `dev/plans/2026-08-14_thesaurus.md`
("à côté de Theia/OZCAR ou dedans") a donc sa réponse, et la mise en
œuvre devient le premier chantier qui débloque les modules.
