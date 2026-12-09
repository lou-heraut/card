---
hide:
  - toc
---

# `epsilon-T_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-T_season                                             4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ epsilon-T_DJF
       Winter flow elasticity to air temperatures
       Months of December, January, and February

     ◇ epsilon-T_MAM
       Spring flow elasticity to air temperatures
       Months of March, April, and May

     ◇ epsilon-T_JJA
       Summer flow elasticity to air temperatures
       Months of June, July, and August

     ◇ epsilon-T_SON
       Autumn flow elasticity to air temperatures
       Months of September, October, and November

         season ─ by season
           form ─ scalar
        purpose ─ climate sensitivity
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], TJ [°C]

            ╷
            ├── QS = nanmean(QJ)
            │   └─ Mean flow
            ├── TS = nanmean(TJ)
            │   └─ Mean temperatures
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QS, TS
            ╷
            ├── epsilon-T_DJF = elasticity()
            │   │  Q=QS_DJF, X=TS_DJF
            │   └─ Calculation of elasticity ε
            ├── epsilon-T_MAM = elasticity()
            │   │  Q=QS_MAM, X=TS_MAM
            │   └─ Calculation of elasticity ε
            ├── epsilon-T_JJA = elasticity()
            │   │  Q=QS_JJA, X=TS_JJA
            │   └─ Calculation of elasticity ε
            ├── epsilon-T_SON = elasticity()
            │   │  Q=QS_SON, X=TS_SON
            │   └─ Calculation of elasticity ε
            │    ◦ No temporal aggregation
            ▼
           epsilon-T_DJF, epsilon-T_MAM, epsilon-T_JJA, epsilon-T_SON

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-T_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:f89146c3050074a9ed58afff84c75fb0153bf946</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-T_season                                             4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ epsilon-T_DJF
       Élasticité hivernale du débit aux températures de l'air
       Mois de décembre, janvier et février

     ◇ epsilon-T_MAM
       Élasticité printanière du débit aux températures de l'air
       Mois de mars, avril et mai

     ◇ epsilon-T_JJA
       Élasticité estivale du débit aux températures de l'air
       Mois de juin, juillet et août

     ◇ epsilon-T_SON
       Élasticité automnale du débit aux températures de l'air
       Mois de septembre, octobre et novembre

         saison ─ par saison
          forme ─ scalaire
       finalité ─ sensibilité climatique
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], TJ [°C]

            ╷
            ├── QS = nanmean(QJ)
            │   └─ Débit moyen
            ├── TS = nanmean(TJ)
            │   └─ Températures moyennes
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QS, TS
            ╷
            ├── epsilon-T_DJF = elasticity()
            │   │  Q=QS_DJF, X=TS_DJF
            │   └─ Calcul de l'élasticité ε
            ├── epsilon-T_MAM = elasticity()
            │   │  Q=QS_MAM, X=TS_MAM
            │   └─ Calcul de l'élasticité ε
            ├── epsilon-T_JJA = elasticity()
            │   │  Q=QS_JJA, X=TS_JJA
            │   └─ Calcul de l'élasticité ε
            ├── epsilon-T_SON = elasticity()
            │   │  Q=QS_SON, X=TS_SON
            │   └─ Calcul de l'élasticité ε
            │    ◦ Aucune agrégation temporelle
            ▼
           epsilon-T_DJF, epsilon-T_MAM, epsilon-T_JJA, epsilon-T_SON

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-T_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:f89146c3050074a9ed58afff84c75fb0153bf946</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#epsilon-T_DJF"><code>epsilon-T_DJF</code></a></dt><dd><span lang="en">Winter flow elasticity to air temperatures</span><span lang="fr">Élasticité hivernale du débit aux températures de l'air</span><span class="u">without unit</span></dd><dt><a href="../../catalogue/#epsilon-T_MAM"><code>epsilon-T_MAM</code></a></dt><dd><span lang="en">Spring flow elasticity to air temperatures</span><span lang="fr">Élasticité printanière du débit aux températures de l'air</span><span class="u">without unit</span></dd><dt><a href="../../catalogue/#epsilon-T_JJA"><code>epsilon-T_JJA</code></a></dt><dd><span lang="en">Summer flow elasticity to air temperatures</span><span lang="fr">Élasticité estivale du débit aux températures de l'air</span><span class="u">without unit</span></dd><dt><a href="../../catalogue/#epsilon-T_SON"><code>epsilon-T_SON</code></a></dt><dd><span lang="en">Autumn flow elasticity to air temperatures</span><span lang="fr">Élasticité automnale du débit aux températures de l'air</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/climate-sensitivity/scalar/epsilon-T_season.yaml) &middot; [back to the catalogue](../catalogue.md)
