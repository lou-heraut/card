> **Statut : en attente de la nomenclature
> (`dev/plans/2026-12-06_nomenclature.md`), ouvert le 2026-12-06.**
> Depuis le 2026-12-14, les étapes 1, 3 et 4 et la préparation de la 7 se
> font sur la branche `nomenclature`, juste après son étape B6 (B6 bis
> de `dev/plans/2026-12-08_nomenclature-application.md`), l'étape 5 passe
> dans la relecture de B8, et les étapes 6 à 9 suivent la fusion. Les
> étapes 1 et 3 sont à récrire une fois les noms fixés : la famille
> `input/` disparaît dans `variable/` (`dev/decisions.md`), et
> `inputs.yaml` dans le registre de la nomenclature,
> `src/card/nomenclature.yaml` (décidé le 2026-12-08, plan de
> nomenclature, "Ce qui est décidé"). Les libellés
> relus à l'étape 2 restent valables, sous les nouveaux sigles. Donner au thésaurus des
> adresses qui ne changeront plus, pour que les modules `get-data-*` du
> lab puissent citer les grandeurs de card
> (`dev/messages/2026-12-06_card-api-lab.md`). Les décisions et leurs
> raisons sont dans `dev/decisions.md`, section "Le thésaurus a ses
> propres adresses". Ce fichier porte les étapes et ce qui reste ouvert.
> Il reste en place une fois terminé, avec son état ici.

# Des adresses stables pour le thésaurus

## Comment marche la redirection

`https://w3id.org/card/input/Q` ne stocke rien. Le serveur de w3id
répond "303, voir ailleurs" et renvoie vers l'endroit où card sert son
vocabulaire. Ce qu'il renvoie dépend de ce que le client demande :

- un programme qui demande du RDF (`Accept: text/turtle`) reçoit
  `docs/card.ttl`, déjà servi par le site à
  `https://lou-heraut.github.io/card/card.ttl` (vérifié le 2026-12-06)
- un navigateur reçoit une page lisible

Les règles tiennent dans un fichier `ids/card/.htaccess` du dépôt public
`perma-id/w3id.org`, avec les contacts de qui en répond, dont un compte
GitHub. On l'ajoute par une demande de modification sur ce dépôt,
vérifiée par leurs contrôles automatiques puis acceptée par un de leurs
mainteneurs (README de `perma-id/w3id.org`, lu le 2026-12-06). L'espace
`card` y était libre ce jour-là. I-ADOPT fait exactement cela vers
GitHub Pages (`ids/iadopt/.htaccess`). Changer d'hébergeur un jour,
c'est modifier ce fichier, et les adresses ne bougent pas.

## Les étapes

1. [ ] **Chaque entrée dit la grandeur qu'elle attend.** Un champ dans
   `inputs.yaml` (`Q_obs` attend `Q`, `ET0_obs` attend `ETP`...), que le
   linter vérifie, et que le générateur émet. La propriété RDF se choisit
   en codant : `skos:broader` convient à `Q_obs`, pas à `Q_lim`, un seuil
   n'étant pas une sorte de débit moyen journalier.
2. [ ] **Les libellés relus le 2026-12-06**, puis régénérer le catalogue.
   - `Q` : "débit moyen journalier" / "daily mean discharge", le libellé
     du Sandre pour `QmJ`. `Q_obs` et `Q_sim` suivent.
   - `T` : "température moyenne journalière de l'air" / "daily mean air
     temperature". `T_obs` suit.
   - `Q_lim` et `S` perdent "(colonne constante)". La description des
     fiches `rp-*` le dit déjà, et `alignments.yaml` les marque
     `parameter: true`.
3. [ ] **Le générateur n'émet que les entrées qu'une fiche emploie.**
4. [ ] **La liste des noms retirés**, vide, avec son format, sa lecture
   par le générateur (`owl:deprecated`, `dcterms:isReplacedBy`) et le
   test qui compare la génération au `card.ttl` committé. Le test compare
   les chemins et non les adresses entières, sans quoi le changement de
   base de l'étape 6 le ferait échouer. Il lit le fichier d'avant la
   régénération, puisque le test de fraîcheur de `tests/test_skos.py`
   réécrit `card.ttl` en place. La même étape traite les changements de
   sens. Le générateur tire d'une liste lisible par une machine une note
   d'historique (`skos:historyNote`) sur le concept, qui dit son sens
   d'avant et la version du changement (`dev/decisions.md`).
5. [ ] **La promesse écrite** : quelles adresses sont garanties, dans la
   description du vocabulaire et sur le site.
6. [ ] **La base** : `BASE = "https://w3id.org/card/"` dans
   `scripts/generate_skos.py`, puis régénérer. Si une version est coupée
   en même temps, régénérer après `set_version.py`.
7. [ ] **La demande à w3id** : `ids/card/.htaccess`, préparé ici et testé
   avec leur outil de contrôle, puis ouvert par Lou depuis son compte
   GitHub.
8. [ ] **Le dire au lab** : un message dans `../card-api-lab/dev/messages/`,
   avec les adresses des grandeurs, et la demande qu'une donnée cite la
   version de card avec l'adresse, sans quoi un changement de sens ne se
   voit pas.
9. [ ] L'entrée du CHANGELOG, et la question de la version.

## Ce qui reste ouvert

- **Un second mainteneur** de l'espace w3id, pour que les adresses ne
  dépendent pas d'un seul compte : Jean-Philippe Vidal, référent
  scientifique, déjà mainteneur de card et d'accord (Lou, 2026-12-06).
  Ses coordonnées sont dans `AUTHORS`. Il n'a pas de compte GitHub : il
  figure comme contact dans le `.htaccess`, et w3id accepte aussi les
  demandes par courriel (README de `perma-id/w3id.org`).
- **La page que reçoit un navigateur** : le catalogue actuel, ou une page
  par concept engendrée depuis `card.ttl`. Réversible, elle se change
  dans le `.htaccess`.

## Ce qui vient après, hors de ce plan

Dans `ROADMAP.md` : relier les données aux fiches par grandeur, exposer
les codes UCUM, revoir les deux alignements CF.
