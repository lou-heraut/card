---
hide:
  - toc
---

# `RM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RM_month                                                    12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RM_jan
       Cumulative daily precipitation for each January

     ◇ RM_feb
       Cumulative daily precipitation for each February

     ◇ RM_mar
       Cumulative daily precipitation for each March

     ◇ RM_apr
       Cumulative daily precipitation for each April

     ◇ RM_may
       Cumulative daily precipitation for each May

     ◇ RM_jun
       Cumulative daily precipitation for each June

     ◇ RM_jul
       Cumulative daily precipitation for each July

     ◇ RM_aug
       Cumulative daily precipitation for each August

     ◇ RM_sep
       Cumulative daily precipitation for each September

     ◇ RM_oct
       Cumulative daily precipitation for each October

     ◇ RM_nov
       Cumulative daily precipitation for each November

     ◇ RM_dec
       Cumulative daily precipitation for each December

     phenomenon ─ mean precipitation
         season ─ by month
           form ─ series
           unit ─ mm
          input ─ RJ [mm]

            ╷
            ├── nansum_strict(RJ)
            │   └─ Sum
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4577f0a236f7408a39acaf3ba5a6a2788b4ea64d</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RM_month                                                    12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RM_jan
       Cumul des précipitations journalières de chaque janvier

     ◇ RM_feb
       Cumul des précipitations journalières de chaque février

     ◇ RM_mar
       Cumul des précipitations journalières de chaque mars

     ◇ RM_apr
       Cumul des précipitations journalières de chaque avril

     ◇ RM_may
       Cumul des précipitations journalières de chaque mai

     ◇ RM_jun
       Cumul des précipitations journalières de chaque juin

     ◇ RM_jul
       Cumul des précipitations journalières de chaque juillet

     ◇ RM_aug
       Cumul des précipitations journalières de chaque août

     ◇ RM_sep
       Cumul des précipitations journalières de chaque septembre

     ◇ RM_oct
       Cumul des précipitations journalières de chaque octobre

     ◇ RM_nov
       Cumul des précipitations journalières de chaque novembre

     ◇ RM_dec
       Cumul des précipitations journalières de chaque décembre

      phénomène ─ précipitations moyennes
         saison ─ par mois
          forme ─ série
          unité ─ mm
         entrée ─ RJ [mm]

            ╷
            ├── nansum_strict(RJ)
            │   └─ Somme
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4577f0a236f7408a39acaf3ba5a6a2788b4ea64d</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RM_jan"><code>RM_jan</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each January</span><span lang="fr">Cumul des précipitations journalières de chaque janvier</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_feb"><code>RM_feb</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each February</span><span lang="fr">Cumul des précipitations journalières de chaque février</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_mar"><code>RM_mar</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each March</span><span lang="fr">Cumul des précipitations journalières de chaque mars</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_apr"><code>RM_apr</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each April</span><span lang="fr">Cumul des précipitations journalières de chaque avril</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_may"><code>RM_may</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each May</span><span lang="fr">Cumul des précipitations journalières de chaque mai</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_jun"><code>RM_jun</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each June</span><span lang="fr">Cumul des précipitations journalières de chaque juin</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_jul"><code>RM_jul</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each July</span><span lang="fr">Cumul des précipitations journalières de chaque juillet</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_aug"><code>RM_aug</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each August</span><span lang="fr">Cumul des précipitations journalières de chaque août</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_sep"><code>RM_sep</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each September</span><span lang="fr">Cumul des précipitations journalières de chaque septembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_oct"><code>RM_oct</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each October</span><span lang="fr">Cumul des précipitations journalières de chaque octobre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_nov"><code>RM_nov</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each November</span><span lang="fr">Cumul des précipitations journalières de chaque novembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RM_dec"><code>RM_dec</code></a></dt><dd><span lang="en">Cumulative daily precipitation for each December</span><span lang="fr">Cumul des précipitations journalières de chaque décembre</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/series/RM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
