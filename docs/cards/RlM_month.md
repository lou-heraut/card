---
hide:
  - toc
---

# `RlM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RlM_month                                                   12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RlM_jan
       Cumulative daily liquid precipitation for each January

     ◇ RlM_feb
       Cumulative daily liquid precipitation for each February

     ◇ RlM_mar
       Cumulative daily liquid precipitation for each March

     ◇ RlM_apr
       Cumulative daily liquid precipitation for each April

     ◇ RlM_may
       Cumulative daily liquid precipitation for each May

     ◇ RlM_jun
       Cumulative daily liquid precipitation for each June

     ◇ RlM_jul
       Cumulative daily liquid precipitation for each July

     ◇ RlM_aug
       Cumulative daily liquid precipitation for each August

     ◇ RlM_sep
       Cumulative daily liquid precipitation for each September

     ◇ RlM_oct
       Cumulative daily liquid precipitation for each October

     ◇ RlM_nov
       Cumulative daily liquid precipitation for each November

     ◇ RlM_dec
       Cumulative daily liquid precipitation for each December

     phenomenon ─ mean precipitation
         season ─ by month
           form ─ series
           unit ─ mm
          input ─ RlJ [mm]

            ╷
            ├── nansum_strict(RlJ)
            │   └─ Sum
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RlM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RlM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4927d6a8a31b7d9be27c95ef230bd8629d10e075</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RlM_month                                                   12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RlM_jan
       Cumul des précipitations liquides journalières de chaque janvier

     ◇ RlM_feb
       Cumul des précipitations liquides journalières de chaque février

     ◇ RlM_mar
       Cumul des précipitations liquides journalières de chaque mars

     ◇ RlM_apr
       Cumul des précipitations liquides journalières de chaque avril

     ◇ RlM_may
       Cumul des précipitations liquides journalières de chaque mai

     ◇ RlM_jun
       Cumul des précipitations liquides journalières de chaque juin

     ◇ RlM_jul
       Cumul des précipitations liquides journalières de chaque juillet

     ◇ RlM_aug
       Cumul des précipitations liquides journalières de chaque août

     ◇ RlM_sep
       Cumul des précipitations liquides journalières de chaque septembre

     ◇ RlM_oct
       Cumul des précipitations liquides journalières de chaque octobre

     ◇ RlM_nov
       Cumul des précipitations liquides journalières de chaque novembre

     ◇ RlM_dec
       Cumul des précipitations liquides journalières de chaque décembre

      phénomène ─ précipitations moyennes
         saison ─ par mois
          forme ─ série
          unité ─ mm
         entrée ─ RlJ [mm]

            ╷
            ├── nansum_strict(RlJ)
            │   └─ Somme
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RlM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RlM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4927d6a8a31b7d9be27c95ef230bd8629d10e075</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RlM_jan"><code>RlM_jan</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each January</span><span lang="fr">Cumul des précipitations liquides journalières de chaque janvier</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_feb"><code>RlM_feb</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each February</span><span lang="fr">Cumul des précipitations liquides journalières de chaque février</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_mar"><code>RlM_mar</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each March</span><span lang="fr">Cumul des précipitations liquides journalières de chaque mars</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_apr"><code>RlM_apr</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each April</span><span lang="fr">Cumul des précipitations liquides journalières de chaque avril</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_may"><code>RlM_may</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each May</span><span lang="fr">Cumul des précipitations liquides journalières de chaque mai</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_jun"><code>RlM_jun</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each June</span><span lang="fr">Cumul des précipitations liquides journalières de chaque juin</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_jul"><code>RlM_jul</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each July</span><span lang="fr">Cumul des précipitations liquides journalières de chaque juillet</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_aug"><code>RlM_aug</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each August</span><span lang="fr">Cumul des précipitations liquides journalières de chaque août</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_sep"><code>RlM_sep</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each September</span><span lang="fr">Cumul des précipitations liquides journalières de chaque septembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_oct"><code>RlM_oct</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each October</span><span lang="fr">Cumul des précipitations liquides journalières de chaque octobre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_nov"><code>RlM_nov</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each November</span><span lang="fr">Cumul des précipitations liquides journalières de chaque novembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlM_dec"><code>RlM_dec</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation for each December</span><span lang="fr">Cumul des précipitations liquides journalières de chaque décembre</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/series/RlM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
