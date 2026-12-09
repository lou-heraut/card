---
hide:
  - toc
---

# `dtRM_ge50mm_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRM_ge50mm_month                                           12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRM_ge50mm_jan
       Number of extreme rain days for each January
       Number of days with at least 50 mm of precipitation for each January

     ◇ dtRM_ge50mm_feb
       Number of extreme rain days for each February
       Number of days with at least 50 mm of precipitation for each February

     ◇ dtRM_ge50mm_mar
       Number of extreme rain days for each March
       Number of days with at least 50 mm of precipitation for each March

     ◇ dtRM_ge50mm_apr
       Number of extreme rain days for each April
       Number of days with at least 50 mm of precipitation for each April

     ◇ dtRM_ge50mm_may
       Number of extreme rain days for each May
       Number of days with at least 50 mm of precipitation for each May

     ◇ dtRM_ge50mm_jun
       Number of extreme rain days for each June
       Number of days with at least 50 mm of precipitation for each June

     ◇ dtRM_ge50mm_jul
       Number of extreme rain days for each July
       Number of days with at least 50 mm of precipitation for each July

     ◇ dtRM_ge50mm_aug
       Number of extreme rain days for each August
       Number of days with at least 50 mm of precipitation for each August

     ◇ dtRM_ge50mm_sep
       Number of extreme rain days for each September
       Number of days with at least 50 mm of precipitation for each September

     ◇ dtRM_ge50mm_oct
       Number of extreme rain days for each October
       Number of days with at least 50 mm of precipitation for each October

     ◇ dtRM_ge50mm_nov
       Number of extreme rain days for each November
       Number of days with at least 50 mm of precipitation for each November

     ◇ dtRM_ge50mm_dec
       Number of extreme rain days for each December
       Number of days with at least 50 mm of precipitation for each December

     phenomenon ─ heavy rain
         season ─ by month
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, duration
            │   └─ Number of days with precipitation of at least 50 mm
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtRM_ge50mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/dtRM_ge50mm_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:0f6ffdbf5d39fb34e8224d1a9e9487a7989492a9</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRM_ge50mm_month                                           12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRM_ge50mm_jan
       Nombre de jours de pluie extrême de chaque janvier
       Nombre de jours avec au moins 50 mm de précipitations de chaque janvier

     ◇ dtRM_ge50mm_feb
       Nombre de jours de pluie extrême de chaque février
       Nombre de jours avec au moins 50 mm de précipitations de chaque février

     ◇ dtRM_ge50mm_mar
       Nombre de jours de pluie extrême de chaque mars
       Nombre de jours avec au moins 50 mm de précipitations de chaque mars

     ◇ dtRM_ge50mm_apr
       Nombre de jours de pluie extrême de chaque avril
       Nombre de jours avec au moins 50 mm de précipitations de chaque avril

     ◇ dtRM_ge50mm_may
       Nombre de jours de pluie extrême de chaque mai
       Nombre de jours avec au moins 50 mm de précipitations de chaque mai

     ◇ dtRM_ge50mm_jun
       Nombre de jours de pluie extrême de chaque juin
       Nombre de jours avec au moins 50 mm de précipitations de chaque juin

     ◇ dtRM_ge50mm_jul
       Nombre de jours de pluie extrême de chaque juillet
       Nombre de jours avec au moins 50 mm de précipitations de chaque juillet

     ◇ dtRM_ge50mm_aug
       Nombre de jours de pluie extrême de chaque août
       Nombre de jours avec au moins 50 mm de précipitations de chaque août

     ◇ dtRM_ge50mm_sep
       Nombre de jours de pluie extrême de chaque septembre
       Nombre de jours avec au moins 50 mm de précipitations de chaque
       septembre

     ◇ dtRM_ge50mm_oct
       Nombre de jours de pluie extrême de chaque octobre
       Nombre de jours avec au moins 50 mm de précipitations de chaque octobre

     ◇ dtRM_ge50mm_nov
       Nombre de jours de pluie extrême de chaque novembre
       Nombre de jours avec au moins 50 mm de précipitations de chaque
       novembre

     ◇ dtRM_ge50mm_dec
       Nombre de jours de pluie extrême de chaque décembre
       Nombre de jours avec au moins 50 mm de précipitations de chaque
       décembre

      phénomène ─ pluies fortes
         saison ─ par mois
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, durée
            │   └─ Nombre de jours avec des précipitations d'au moins 50 mm
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtRM_ge50mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/dtRM_ge50mm_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:0f6ffdbf5d39fb34e8224d1a9e9487a7989492a9</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtRM_ge50mm_jan"><code>dtRM_ge50mm_jan</code></a></dt><dd><span lang="en">Number of extreme rain days for each January</span><span lang="fr">Nombre de jours de pluie extrême de chaque janvier</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_feb"><code>dtRM_ge50mm_feb</code></a></dt><dd><span lang="en">Number of extreme rain days for each February</span><span lang="fr">Nombre de jours de pluie extrême de chaque février</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_mar"><code>dtRM_ge50mm_mar</code></a></dt><dd><span lang="en">Number of extreme rain days for each March</span><span lang="fr">Nombre de jours de pluie extrême de chaque mars</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_apr"><code>dtRM_ge50mm_apr</code></a></dt><dd><span lang="en">Number of extreme rain days for each April</span><span lang="fr">Nombre de jours de pluie extrême de chaque avril</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_may"><code>dtRM_ge50mm_may</code></a></dt><dd><span lang="en">Number of extreme rain days for each May</span><span lang="fr">Nombre de jours de pluie extrême de chaque mai</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_jun"><code>dtRM_ge50mm_jun</code></a></dt><dd><span lang="en">Number of extreme rain days for each June</span><span lang="fr">Nombre de jours de pluie extrême de chaque juin</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_jul"><code>dtRM_ge50mm_jul</code></a></dt><dd><span lang="en">Number of extreme rain days for each July</span><span lang="fr">Nombre de jours de pluie extrême de chaque juillet</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_aug"><code>dtRM_ge50mm_aug</code></a></dt><dd><span lang="en">Number of extreme rain days for each August</span><span lang="fr">Nombre de jours de pluie extrême de chaque août</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_sep"><code>dtRM_ge50mm_sep</code></a></dt><dd><span lang="en">Number of extreme rain days for each September</span><span lang="fr">Nombre de jours de pluie extrême de chaque septembre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_oct"><code>dtRM_ge50mm_oct</code></a></dt><dd><span lang="en">Number of extreme rain days for each October</span><span lang="fr">Nombre de jours de pluie extrême de chaque octobre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_nov"><code>dtRM_ge50mm_nov</code></a></dt><dd><span lang="en">Number of extreme rain days for each November</span><span lang="fr">Nombre de jours de pluie extrême de chaque novembre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge50mm_dec"><code>dtRM_ge50mm_dec</code></a></dt><dd><span lang="en">Number of extreme rain days for each December</span><span lang="fr">Nombre de jours de pluie extrême de chaque décembre</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/heavy-rain/series/dtRM_ge50mm_month.yaml) &middot; [back to the catalogue](../catalogue.md)
