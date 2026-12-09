---
hide:
  - toc
---

# `epsilon-R_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-R_season                                             4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ epsilon-R_DJF
       Winter flow elasticity to precipitation
       Months of December, January, and February

     ◇ epsilon-R_MAM
       Spring flow elasticity to precipitation
       Months of March, April, and May

     ◇ epsilon-R_JJA
       Summer flow elasticity to precipitation
       Months of June, July, and August

     ◇ epsilon-R_SON
       Autumn flow elasticity to precipitation
       Months of September, October, and November

         season ─ by season
           form ─ scalar
        purpose ─ climate sensitivity
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], RJ [mm]

            ╷
            ├── QS = nanmean(QJ)
            │   └─ Mean flow
            ├── iRS = nanmean(RJ)
            │   └─ Mean total precipitation
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QS, iRS
            ╷
            ├── epsilon-R_DJF = elasticity()
            │   │  Q=QS_DJF, X=iRS_DJF
            │   └─ Calculation of elasticity ε
            ├── epsilon-R_MAM = elasticity()
            │   │  Q=QS_MAM, X=iRS_MAM
            │   └─ Calculation of elasticity ε
            ├── epsilon-R_JJA = elasticity()
            │   │  Q=QS_JJA, X=iRS_JJA
            │   └─ Calculation of elasticity ε
            ├── epsilon-R_SON = elasticity()
            │   │  Q=QS_SON, X=iRS_SON
            │   └─ Calculation of elasticity ε
            │    ◦ No temporal aggregation
            ▼
           epsilon-R_DJF, epsilon-R_MAM, epsilon-R_JJA, epsilon-R_SON

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-R_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9737ef901a907a55323813289721d0a088fe6bc4</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  epsilon-R_season                                             4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ epsilon-R_DJF
       Élasticité hivernale du débit aux précipitations
       Mois de décembre, janvier et février

     ◇ epsilon-R_MAM
       Élasticité printanière du débit aux précipitations
       Mois de mars, avril et mai

     ◇ epsilon-R_JJA
       Élasticité estivale du débit aux précipitations
       Mois de juin, juillet et août

     ◇ epsilon-R_SON
       Élasticité automnale du débit aux précipitations
       Mois de septembre, octobre et novembre

         saison ─ par saison
          forme ─ scalaire
       finalité ─ sensibilité climatique
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], RJ [mm]

            ╷
            ├── QS = nanmean(QJ)
            │   └─ Débit moyen
            ├── iRS = nanmean(RJ)
            │   └─ Précipitations totales moyennes
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QS, iRS
            ╷
            ├── epsilon-R_DJF = elasticity()
            │   │  Q=QS_DJF, X=iRS_DJF
            │   └─ Calcul de l'élasticité ε
            ├── epsilon-R_MAM = elasticity()
            │   │  Q=QS_MAM, X=iRS_MAM
            │   └─ Calcul de l'élasticité ε
            ├── epsilon-R_JJA = elasticity()
            │   │  Q=QS_JJA, X=iRS_JJA
            │   └─ Calcul de l'élasticité ε
            ├── epsilon-R_SON = elasticity()
            │   │  Q=QS_SON, X=iRS_SON
            │   └─ Calcul de l'élasticité ε
            │    ◦ Aucune agrégation temporelle
            ▼
           epsilon-R_DJF, epsilon-R_MAM, epsilon-R_JJA, epsilon-R_SON

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/epsilon-R_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9737ef901a907a55323813289721d0a088fe6bc4</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#epsilon-R_DJF"><code>epsilon-R_DJF</code></a></dt><dd><span lang="en">Winter flow elasticity to precipitation</span><span lang="fr">Élasticité hivernale du débit aux précipitations</span><span class="u">without unit</span></dd><dt><a href="../../catalogue/#epsilon-R_MAM"><code>epsilon-R_MAM</code></a></dt><dd><span lang="en">Spring flow elasticity to precipitation</span><span lang="fr">Élasticité printanière du débit aux précipitations</span><span class="u">without unit</span></dd><dt><a href="../../catalogue/#epsilon-R_JJA"><code>epsilon-R_JJA</code></a></dt><dd><span lang="en">Summer flow elasticity to precipitation</span><span lang="fr">Élasticité estivale du débit aux précipitations</span><span class="u">without unit</span></dd><dt><a href="../../catalogue/#epsilon-R_SON"><code>epsilon-R_SON</code></a></dt><dd><span lang="en">Autumn flow elasticity to precipitation</span><span lang="fr">Élasticité automnale du débit aux précipitations</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/climate-sensitivity/scalar/epsilon-R_season.yaml) &middot; [back to the catalogue](../catalogue.md)
