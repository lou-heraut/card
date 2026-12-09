---
hide:
  - toc
---

# `dtRM_ge1mm_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRM_ge1mm_month                                            12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRM_ge1mm_jan
       Number of rainy days of each January
       Number of days with at least 1 mm of precipitation of each January

     ◇ dtRM_ge1mm_feb
       Number of rainy days of each February
       Number of days with at least 1 mm of precipitation of each February

     ◇ dtRM_ge1mm_mar
       Number of rainy days of each March
       Number of days with at least 1 mm of precipitation of each March

     ◇ dtRM_ge1mm_apr
       Number of rainy days of each April
       Number of days with at least 1 mm of precipitation of each April

     ◇ dtRM_ge1mm_may
       Number of rainy days of each May
       Number of days with at least 1 mm of precipitation of each May

     ◇ dtRM_ge1mm_jun
       Number of rainy days of each June
       Number of days with at least 1 mm of precipitation of each June

     ◇ dtRM_ge1mm_jul
       Number of rainy days of each July
       Number of days with at least 1 mm of precipitation of each July

     ◇ dtRM_ge1mm_aug
       Number of rainy days of each August
       Number of days with at least 1 mm of precipitation of each August

     ◇ dtRM_ge1mm_sep
       Number of rainy days of each September
       Number of days with at least 1 mm of precipitation of each September

     ◇ dtRM_ge1mm_oct
       Number of rainy days of each October
       Number of days with at least 1 mm of precipitation of each October

     ◇ dtRM_ge1mm_nov
       Number of rainy days of each November
       Number of days with at least 1 mm of precipitation of each November

     ◇ dtRM_ge1mm_dec
       Number of rainy days of each December
       Number of days with at least 1 mm of precipitation of each December

     phenomenon ─ wet days
         season ─ by month
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, duration
            │   └─ Number of days with precipitation of at least 1 mm
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtRM_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtRM_ge1mm_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:7398595fbb80daf1a282ce2f6dc204b1dd2f74e9</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRM_ge1mm_month                                            12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtRM_ge1mm_jan
       Nombre de jours pluvieux de chaque janvier
       Nombre de jours avec au moins 1 mm de précipitations de chaque janvier

     ◇ dtRM_ge1mm_feb
       Nombre de jours pluvieux de chaque février
       Nombre de jours avec au moins 1 mm de précipitations de chaque février

     ◇ dtRM_ge1mm_mar
       Nombre de jours pluvieux de chaque mars
       Nombre de jours avec au moins 1 mm de précipitations de chaque mars

     ◇ dtRM_ge1mm_apr
       Nombre de jours pluvieux de chaque avril
       Nombre de jours avec au moins 1 mm de précipitations de chaque avril

     ◇ dtRM_ge1mm_may
       Nombre de jours pluvieux de chaque mai
       Nombre de jours avec au moins 1 mm de précipitations de chaque mai

     ◇ dtRM_ge1mm_jun
       Nombre de jours pluvieux de chaque juin
       Nombre de jours avec au moins 1 mm de précipitations de chaque juin

     ◇ dtRM_ge1mm_jul
       Nombre de jours pluvieux de chaque juillet
       Nombre de jours avec au moins 1 mm de précipitations de chaque juillet

     ◇ dtRM_ge1mm_aug
       Nombre de jours pluvieux de chaque août
       Nombre de jours avec au moins 1 mm de précipitations de chaque août

     ◇ dtRM_ge1mm_sep
       Nombre de jours pluvieux de chaque septembre
       Nombre de jours avec au moins 1 mm de précipitations de chaque
       septembre

     ◇ dtRM_ge1mm_oct
       Nombre de jours pluvieux de chaque octobre
       Nombre de jours avec au moins 1 mm de précipitations de chaque octobre

     ◇ dtRM_ge1mm_nov
       Nombre de jours pluvieux de chaque novembre
       Nombre de jours avec au moins 1 mm de précipitations de chaque novembre

     ◇ dtRM_ge1mm_dec
       Nombre de jours pluvieux de chaque décembre
       Nombre de jours avec au moins 1 mm de précipitations de chaque décembre

      phénomène ─ jours pluvieux
         saison ─ par mois
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, durée
            │   └─ Nombre de jours avec des précipitations d'au moins 1 mm
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtRM_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtRM_ge1mm_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:7398595fbb80daf1a282ce2f6dc204b1dd2f74e9</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtRM_ge1mm_jan"><code>dtRM_ge1mm_jan</code></a></dt><dd><span lang="en">Number of rainy days of each January</span><span lang="fr">Nombre de jours pluvieux de chaque janvier</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_feb"><code>dtRM_ge1mm_feb</code></a></dt><dd><span lang="en">Number of rainy days of each February</span><span lang="fr">Nombre de jours pluvieux de chaque février</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_mar"><code>dtRM_ge1mm_mar</code></a></dt><dd><span lang="en">Number of rainy days of each March</span><span lang="fr">Nombre de jours pluvieux de chaque mars</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_apr"><code>dtRM_ge1mm_apr</code></a></dt><dd><span lang="en">Number of rainy days of each April</span><span lang="fr">Nombre de jours pluvieux de chaque avril</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_may"><code>dtRM_ge1mm_may</code></a></dt><dd><span lang="en">Number of rainy days of each May</span><span lang="fr">Nombre de jours pluvieux de chaque mai</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_jun"><code>dtRM_ge1mm_jun</code></a></dt><dd><span lang="en">Number of rainy days of each June</span><span lang="fr">Nombre de jours pluvieux de chaque juin</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_jul"><code>dtRM_ge1mm_jul</code></a></dt><dd><span lang="en">Number of rainy days of each July</span><span lang="fr">Nombre de jours pluvieux de chaque juillet</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_aug"><code>dtRM_ge1mm_aug</code></a></dt><dd><span lang="en">Number of rainy days of each August</span><span lang="fr">Nombre de jours pluvieux de chaque août</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_sep"><code>dtRM_ge1mm_sep</code></a></dt><dd><span lang="en">Number of rainy days of each September</span><span lang="fr">Nombre de jours pluvieux de chaque septembre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_oct"><code>dtRM_ge1mm_oct</code></a></dt><dd><span lang="en">Number of rainy days of each October</span><span lang="fr">Nombre de jours pluvieux de chaque octobre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_nov"><code>dtRM_ge1mm_nov</code></a></dt><dd><span lang="en">Number of rainy days of each November</span><span lang="fr">Nombre de jours pluvieux de chaque novembre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtRM_ge1mm_dec"><code>dtRM_ge1mm_dec</code></a></dt><dd><span lang="en">Number of rainy days of each December</span><span lang="fr">Nombre de jours pluvieux de chaque décembre</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/wet-days/series/dtRM_ge1mm_month.yaml) &middot; [back to the catalogue](../catalogue.md)
