---
hide:
  - toc
---

# `dtRS_ge20mm_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRS_ge20mm_season                                           4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRS_ge20mm_DJF
       Number of heavy rain days in winter
       number of days with at least 20 mm of precipitation (months of
       December, January, and February)

     ◇ dtRS_ge20mm_MAM
       Number of heavy rain days in spring
       number of days with at least 20 mm of precipitation (months of March,
       April, and May)

     ◇ dtRS_ge20mm_JJA
       Number of heavy rain days in summer
       number of days with at least 20 mm of precipitation (months of June,
       July, and August)

     ◇ dtRS_ge20mm_SON
       Number of heavy rain days in autumn
       number of days with at least 20 mm of precipitation (months of
       September, October, and November)

     phenomenon ─ heavy rain
         season ─ by season
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, duration
            │   └─ Number of days with precipitation of at least 20 mm
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtRS_ge20mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/dtRS_ge20mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:0e9d094137bf08ca585a37c3d1b955da8479fe5b</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRS_ge20mm_season                                           4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRS_ge20mm_DJF
       Nombre de jours de forte pluie en hiver
       Nombre de jours dans l'hiver avec au moins 20 mm de précipitations
       (mois de décembre, janvier et février)

     ◇ dtRS_ge20mm_MAM
       Nombre de jours de forte pluie au printemps
       Nombre de jours au printemps avec au moins 20 mm de précipitations
       (mois de mars, avril et mai)

     ◇ dtRS_ge20mm_JJA
       Nombre de jours de forte pluie en été
       Nombre de jours en été avec au moins 20 mm de précipitations (mois de
       juin, juillet et août)

     ◇ dtRS_ge20mm_SON
       Nombre de jours de forte pluie en automne
       Nombre de jours en automne avec au moins 20 mm de précipitations (mois
       de septembre, octobre et novembre)

      phénomène ─ pluies fortes
         saison ─ par saison
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, durée
            │   └─ Nombre de jours avec des précipitations d'au moins 20 mm
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtRS_ge20mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/dtRS_ge20mm_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:0e9d094137bf08ca585a37c3d1b955da8479fe5b</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtRS_ge20mm_DJF"><code>dtRS_ge20mm_DJF</code></a></dt><dd><span lang="en">Number of heavy rain days in winter</span><span lang="fr">Nombre de jours de forte pluie en hiver</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRS_ge20mm_MAM"><code>dtRS_ge20mm_MAM</code></a></dt><dd><span lang="en">Number of heavy rain days in spring</span><span lang="fr">Nombre de jours de forte pluie au printemps</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRS_ge20mm_JJA"><code>dtRS_ge20mm_JJA</code></a></dt><dd><span lang="en">Number of heavy rain days in summer</span><span lang="fr">Nombre de jours de forte pluie en été</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRS_ge20mm_SON"><code>dtRS_ge20mm_SON</code></a></dt><dd><span lang="en">Number of heavy rain days in autumn</span><span lang="fr">Nombre de jours de forte pluie en automne</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/heavy-rain/series/dtRS_ge20mm_season.yaml) &middot; [back to the catalogue](../catalogue.md)
