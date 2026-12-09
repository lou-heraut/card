---
hide:
  - toc
---

# `dtxRS_lt1mm_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRS_lt1mm_season                                           4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtxRS_lt1mm_DJF
       Maximum number of consecutive dry days in winter
       Maximum number of consecutive days in winter with less than 1 mm of
       precipitation (months of December, January, and February)

     ◇ dtxRS_lt1mm_MAM
       Maximum number of consecutive dry days in spring
       Maximum number of consecutive days in spring with less than 1 mm of
       precipitation (months of March, April, and May)

     ◇ dtxRS_lt1mm_JJA
       Maximum number of consecutive dry days in summer
       Maximum number of consecutive days in summer with less than 1 mm of
       precipitation (months of June, July, and August)

     ◇ dtxRS_lt1mm_SON
       Maximum number of consecutive dry days in autumn
       Maximum number of consecutive days in autumn with less than 1 mm of
       precipitation (months of September, October, and November)

     phenomenon ─ dry spells
         season ─ by season
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  RJ &lt; 1, longest episode, duration
            │   └─ Length of the longest period with precipitation below 1 mm
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtxRS_lt1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/dry-spells/series/dtxRS_lt1mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:5830382ba634e8db698ef85cd5f6cfc73b448369</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRS_lt1mm_season                                           4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtxRS_lt1mm_DJF
       Nombre maximal de jours secs consécutifs dans l'hiver
       Nombre maximal de jours consécutifs dans l'hiver avec moins de 1 mm de
       précipitation (mois de décembre, janvier et février)

     ◇ dtxRS_lt1mm_MAM
       Nombre maximal de jours secs consécutifs au printemps
       Nombre maximal de jours consécutifs au printemps avec moins de 1 mm de
       précipitation (mois de mars, avril et mai)

     ◇ dtxRS_lt1mm_JJA
       Nombre maximal de jours secs consécutifs en été
       Nombre maximal de jours consécutifs en été avec moins de 1 mm de
       précipitation (mois de juin, juillet et août)

     ◇ dtxRS_lt1mm_SON
       Nombre maximal de jours secs consécutifs en automne
       Nombre maximal de jours consécutifs en automne avec moins de 1 mm de
       précipitation (mois de septembre, octobre et novembre)

      phénomène ─ périodes sèches
         saison ─ par saison
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  RJ &lt; 1, plus long épisode, durée
            │   └─ Durée de la plus longue période avec des précipitations
            │      inférieures à 1 mm
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtxRS_lt1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/dry-spells/series/dtxRS_lt1mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:5830382ba634e8db698ef85cd5f6cfc73b448369</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtxRS_lt1mm_DJF"><code>dtxRS_lt1mm_DJF</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in winter</span><span lang="fr">Nombre maximal de jours secs consécutifs dans l'hiver</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRS_lt1mm_MAM"><code>dtxRS_lt1mm_MAM</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in spring</span><span lang="fr">Nombre maximal de jours secs consécutifs au printemps</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRS_lt1mm_JJA"><code>dtxRS_lt1mm_JJA</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in summer</span><span lang="fr">Nombre maximal de jours secs consécutifs en été</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRS_lt1mm_SON"><code>dtxRS_lt1mm_SON</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in autumn</span><span lang="fr">Nombre maximal de jours secs consécutifs en automne</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/dry-spells/series/dtxRS_lt1mm_season.yaml) &middot; [back to the catalogue](../catalogue.md)
