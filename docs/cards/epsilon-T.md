---
hide:
  - toc
---

# `epsilon-T`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-T                   Annual flow elasticity to air temperatures  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Relative change in flow for a 1 % relative change in air temperature,
     estimated as the median of the inter-annual departures scaled by their
     means

         season ─ annual
           form ─ scalar
        purpose ─ climate sensitivity
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], TJ [°C]

            ╷
            ├── QA = nanmean(QJ)
            │   └─ Mean flow
            ├── TA = nanmean(TJ)
            │   └─ Mean temperatures
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           QA, TA
            ╷
            ├── elasticity()
            │   │  from QA, TA
            │   └─ Calculation of elasticity ε
            │    ◦ No temporal aggregation
            ▼
           epsilon-T

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-T.yaml
  https://archive.softwareheritage.org/swh:1:cnt:a39750ecb5ff384a317203cee7fb1ad21e14412f</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-T       Élasticité annuelle du débit aux températures de l'air  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Variation relative du débit pour une variation relative de 1 % de la
     température de l'air, estimée par la médiane des écarts inter-annuels
     rapportés à leurs moyennes

         saison ─ annuelle
          forme ─ scalaire
       finalité ─ sensibilité climatique
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], TJ [°C]

            ╷
            ├── QA = nanmean(QJ)
            │   └─ Débit moyen
            ├── TA = nanmean(TJ)
            │   └─ Températures moyennes
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           QA, TA
            ╷
            ├── elasticity()
            │   │  d'après QA, TA
            │   └─ Calcul de l'élasticité ε
            │    ◦ Aucune agrégation temporelle
            ▼
           epsilon-T

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-T.yaml
  https://archive.softwareheritage.org/swh:1:cnt:a39750ecb5ff384a317203cee7fb1ad21e14412f</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#epsilon-T"><code>epsilon-T</code></a></dt><dd><span lang="en">Annual flow elasticity to air temperatures</span><span lang="fr">Élasticité annuelle du débit aux températures de l'air</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/climate-sensitivity/scalar/epsilon-T.yaml) &middot; [back to the catalogue](../catalogue.md)
