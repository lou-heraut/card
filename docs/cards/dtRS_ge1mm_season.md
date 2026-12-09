---
hide:
  - toc
---

# `dtRS_ge1mm_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRS_ge1mm_season                                            4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRS_ge1mm_DJF
       Number of rainy days in winter
       number of days with at least 1 mm of precipitation (months of December,
       January, and February)

     ◇ dtRS_ge1mm_MAM
       Number of rainy days in spring
       number of days with at least 1 mm of precipitation (months of March,
       April, and May)

     ◇ dtRS_ge1mm_JJA
       Number of rainy days in summer
       number of days with at least 1 mm of precipitation (months of June,
       July, and August)

     ◇ dtRS_ge1mm_SON
       Number of rainy days in autumn
       number of days with at least 1 mm of precipitation (months of
       September, October, and November)

     phenomenon ─ wet days
         season ─ by season
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, duration
            │   └─ Number of days with precipitation of at least 1 mm
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtRS_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtRS_ge1mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:add3254f535725533fa8d7ae51a86413891fc469</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRS_ge1mm_season                                            4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRS_ge1mm_DJF
       Nombre de jours pluvieux en hiver
       Nombre de jours dans l'hiver avec au moins 1 mm de précipitations (mois
       de décembre, janvier et février)

     ◇ dtRS_ge1mm_MAM
       Nombre de jours pluvieux au printemps
       Nombre de jours au printemps avec au moins 1 mm de précipitations (mois
       de mars, avril et mai)

     ◇ dtRS_ge1mm_JJA
       Nombre de jours pluvieux en été
       Nombre de jours en été avec au moins 1 mm de précipitations (mois de
       juin, juillet et août)

     ◇ dtRS_ge1mm_SON
       Nombre de jours pluvieux en automne
       Nombre de jours en automne avec au moins 1 mm de précipitations (mois
       de septembre, octobre et novembre)

      phénomène ─ jours pluvieux
         saison ─ par saison
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, durée
            │   └─ Nombre de jours avec des précipitations d'au moins 1 mm
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtRS_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtRS_ge1mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:add3254f535725533fa8d7ae51a86413891fc469</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtRS_ge1mm_DJF"><code>dtRS_ge1mm_DJF</code></a></dt><dd><span lang="en">Number of rainy days in winter</span><span lang="fr">Nombre de jours pluvieux en hiver</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRS_ge1mm_MAM"><code>dtRS_ge1mm_MAM</code></a></dt><dd><span lang="en">Number of rainy days in spring</span><span lang="fr">Nombre de jours pluvieux au printemps</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRS_ge1mm_JJA"><code>dtRS_ge1mm_JJA</code></a></dt><dd><span lang="en">Number of rainy days in summer</span><span lang="fr">Nombre de jours pluvieux en été</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRS_ge1mm_SON"><code>dtRS_ge1mm_SON</code></a></dt><dd><span lang="en">Number of rainy days in autumn</span><span lang="fr">Nombre de jours pluvieux en automne</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/wet-days/series/dtRS_ge1mm_season.yaml) &middot; [back to the catalogue](../catalogue.md)
