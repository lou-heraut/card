---
hide:
  - toc
---

# `dtxRS_ge1mm_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRS_ge1mm_season                                           4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtxRS_ge1mm_DJF
       Maximum number of consecutive rainy days in winter
       Maximum number of consecutive days in winter with at least 1 mm of
       precipitation (months of December, January, and February)

     ◇ dtxRS_ge1mm_MAM
       Maximum number of consecutive rainy days in spring
       Maximum number of consecutive days in spring with at least 1 mm of
       precipitation (months of March, April, and May)

     ◇ dtxRS_ge1mm_JJA
       Maximum number of consecutive rainy days in summer
       Maximum number of consecutive days in summer with at least 1 mm of
       precipitation (months of June, July, and August)

     ◇ dtxRS_ge1mm_SON
       Maximum number of consecutive rainy days in autumn
       Maximum number of consecutive days in autumn with at least 1 mm of
       precipitation (months of September, October, and November)

     phenomenon ─ wet days
         season ─ by season
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  longest episode, duration
            │   └─ Length of the longest period with precipitation of at least
            │      1 mm
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtxRS_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtxRS_ge1mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6da92c13bd18ff7c936f410380468c9070190e25</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRS_ge1mm_season                                           4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtxRS_ge1mm_DJF
       Nombre maximal de jours pluvieux consécutifs dans l'hiver
       Nombre maximal de jours consécutifs dans l'hiver avec au moins 1 mm de
       précipitation (mois de décembre, janvier et février)

     ◇ dtxRS_ge1mm_MAM
       Nombre maximal de jours pluvieux consécutifs au printemps
       Nombre maximal de jours consécutifs au printemps avec au moins 1 mm de
       précipitation (mois de mars, avril et mai)

     ◇ dtxRS_ge1mm_JJA
       Nombre maximal de jours pluvieux consécutifs en été
       Nombre maximal de jours consécutifs en été avec au moins 1 mm de
       précipitation (mois de juin, juillet et août)

     ◇ dtxRS_ge1mm_SON
       Nombre maximal de jours pluvieux consécutifs en automne
       Nombre maximal de jours consécutifs en automne avec au moins 1 mm de
       précipitation (mois de septembre, octobre et novembre)

      phénomène ─ jours pluvieux
         saison ─ par saison
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  plus long épisode, durée
            │   └─ Durée de la plus longue période avec des précipitations
            │      d'au moins 1 mm
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtxRS_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtxRS_ge1mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6da92c13bd18ff7c936f410380468c9070190e25</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtxRS_ge1mm_DJF"><code>dtxRS_ge1mm_DJF</code></a></dt><dd><span lang="en">Maximum number of consecutive rainy days in winter</span><span lang="fr">Nombre maximal de jours pluvieux consécutifs dans l'hiver</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRS_ge1mm_MAM"><code>dtxRS_ge1mm_MAM</code></a></dt><dd><span lang="en">Maximum number of consecutive rainy days in spring</span><span lang="fr">Nombre maximal de jours pluvieux consécutifs au printemps</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRS_ge1mm_JJA"><code>dtxRS_ge1mm_JJA</code></a></dt><dd><span lang="en">Maximum number of consecutive rainy days in summer</span><span lang="fr">Nombre maximal de jours pluvieux consécutifs en été</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRS_ge1mm_SON"><code>dtxRS_ge1mm_SON</code></a></dt><dd><span lang="en">Maximum number of consecutive rainy days in autumn</span><span lang="fr">Nombre maximal de jours pluvieux consécutifs en automne</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/wet-days/series/dtxRS_ge1mm_season.yaml) &middot; [back to the catalogue](../catalogue.md)
