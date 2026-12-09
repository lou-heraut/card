---
hide:
  - toc
---

# `epsilon-R`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-R                      Annual flow elasticity to precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Relative change in flow for a 1 % relative change in precipitation,
     estimated as the median of the inter-annual departures scaled by their
     means

         season ─ annual
           form ─ scalar
        purpose ─ climate sensitivity
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], RJ [mm]

            ╷
            ├── QA = nanmean(QJ)
            │   └─ Mean flow
            ├── iRA = nanmean(RJ)
            │   └─ Mean total precipitation
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           QA, iRA
            ╷
            ├── elasticity()
            │   │  from QA, iRA
            │   └─ Calculation of elasticity ε
            │    ◦ No temporal aggregation
            │    ◦ At most 3 % missing
            ▼
           epsilon-R

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-R.yaml
  https://archive.softwareheritage.org/swh:1:cnt:3760f56c71a2e2b1344017859f8353bf4d223b38</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-R              Élasticité annuelle du débit aux précipitations  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Variation relative du débit pour une variation relative de 1 % des
     précipitations, estimée par la médiane des écarts inter-annuels rapportés
     à leurs moyennes

         saison ─ annuelle
          forme ─ scalaire
       finalité ─ sensibilité climatique
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], RJ [mm]

            ╷
            ├── QA = nanmean(QJ)
            │   └─ Débit moyen
            ├── iRA = nanmean(RJ)
            │   └─ Précipitations totales moyennes
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           QA, iRA
            ╷
            ├── elasticity()
            │   │  d'après QA, iRA
            │   └─ Calcul de l'élasticité ε
            │    ◦ Aucune agrégation temporelle
            │    ◦ Au plus 3 % de lacunes
            ▼
           epsilon-R

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-R.yaml
  https://archive.softwareheritage.org/swh:1:cnt:3760f56c71a2e2b1344017859f8353bf4d223b38</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#epsilon-R"><code>epsilon-R</code></a></dt><dd><span lang="en">Annual flow elasticity to precipitation</span><span lang="fr">Élasticité annuelle du débit aux précipitations</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/climate-sensitivity/scalar/epsilon-R.yaml) &middot; [back to the catalogue](../catalogue.md)
