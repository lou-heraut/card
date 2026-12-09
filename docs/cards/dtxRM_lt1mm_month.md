---
hide:
  - toc
---

# `dtxRM_lt1mm_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRM_lt1mm_month                                           12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtxRM_lt1mm_jan
       Maximum number of consecutive dry days in each January
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each January

     ◇ dtxRM_lt1mm_feb
       Maximum number of consecutive dry days in each February
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each February

     ◇ dtxRM_lt1mm_mar
       Maximum number of consecutive dry days in each March
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each March

     ◇ dtxRM_lt1mm_apr
       Maximum number of consecutive dry days in each April
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each April

     ◇ dtxRM_lt1mm_may
       Maximum number of consecutive dry days in each May
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each May

     ◇ dtxRM_lt1mm_jun
       Maximum number of consecutive dry days in each June
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each June

     ◇ dtxRM_lt1mm_jul
       Maximum number of consecutive dry days in each July
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each July

     ◇ dtxRM_lt1mm_aug
       Maximum number of consecutive dry days in each August
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each August

     ◇ dtxRM_lt1mm_sep
       Maximum number of consecutive dry days in each September
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each September

     ◇ dtxRM_lt1mm_oct
       Maximum number of consecutive dry days in each October
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each October

     ◇ dtxRM_lt1mm_nov
       Maximum number of consecutive dry days in each November
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each November

     ◇ dtxRM_lt1mm_dec
       Maximum number of consecutive dry days in each December
       Maximum number of consecutive days with less than 1 mm of precipitation
       in each December

     phenomenon ─ dry spells
         season ─ by month
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  RJ &lt; 1, longest episode, duration
            │   └─ Length of the longest period with precipitation below 1 mm
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           dtxRM_lt1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/dry-spells/series/dtxRM_lt1mm_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:56a93938be26ebda95e7cf563e815f5b8ab7332d</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRM_lt1mm_month                                           12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ dtxRM_lt1mm_jan
       Nombre maximal de jours secs consécutifs de chaque janvier
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque janvier

     ◇ dtxRM_lt1mm_feb
       Nombre maximal de jours secs consécutifs de chaque février
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque février

     ◇ dtxRM_lt1mm_mar
       Nombre maximal de jours secs consécutifs de chaque mars
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque mars

     ◇ dtxRM_lt1mm_apr
       Nombre maximal de jours secs consécutifs de chaque avril
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque avril

     ◇ dtxRM_lt1mm_may
       Nombre maximal de jours secs consécutifs de chaque mai
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque mai

     ◇ dtxRM_lt1mm_jun
       Nombre maximal de jours secs consécutifs de chaque juin
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque juin

     ◇ dtxRM_lt1mm_jul
       Nombre maximal de jours secs consécutifs de chaque juillet
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque juillet

     ◇ dtxRM_lt1mm_aug
       Nombre maximal de jours secs consécutifs de chaque août
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque août

     ◇ dtxRM_lt1mm_sep
       Nombre maximal de jours secs consécutifs de chaque septembre
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque septembre

     ◇ dtxRM_lt1mm_oct
       Nombre maximal de jours secs consécutifs de chaque octobre
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque octobre

     ◇ dtxRM_lt1mm_nov
       Nombre maximal de jours secs consécutifs de chaque novembre
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque novembre

     ◇ dtxRM_lt1mm_dec
       Nombre maximal de jours secs consécutifs de chaque décembre
       Nombre maximal de jours consécutifs avec moins de 1 mm de précipitation
       de chaque décembre

      phénomène ─ périodes sèches
         saison ─ par mois
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  RJ &lt; 1, plus long épisode, durée
            │   └─ Durée de la plus longue période avec des précipitations
            │      inférieures à 1 mm
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           dtxRM_lt1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/dry-spells/series/dtxRM_lt1mm_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:56a93938be26ebda95e7cf563e815f5b8ab7332d</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtxRM_lt1mm_jan"><code>dtxRM_lt1mm_jan</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each January</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque janvier</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_feb"><code>dtxRM_lt1mm_feb</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each February</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque février</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_mar"><code>dtxRM_lt1mm_mar</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each March</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque mars</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_apr"><code>dtxRM_lt1mm_apr</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each April</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque avril</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_may"><code>dtxRM_lt1mm_may</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each May</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque mai</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_jun"><code>dtxRM_lt1mm_jun</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each June</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque juin</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_jul"><code>dtxRM_lt1mm_jul</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each July</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque juillet</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_aug"><code>dtxRM_lt1mm_aug</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each August</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque août</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_sep"><code>dtxRM_lt1mm_sep</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each September</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque septembre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_oct"><code>dtxRM_lt1mm_oct</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each October</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque octobre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_nov"><code>dtxRM_lt1mm_nov</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each November</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque novembre</span><span class="u">day</span></dd><dt><a href="../../catalogue/#dtxRM_lt1mm_dec"><code>dtxRM_lt1mm_dec</code></a></dt><dd><span lang="en">Maximum number of consecutive dry days in each December</span><span lang="fr">Nombre maximal de jours secs consécutifs de chaque décembre</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/dry-spells/series/dtxRM_lt1mm_month.yaml) &middot; [back to the catalogue](../catalogue.md)
