---
hide:
  - toc
---

# `RsM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RsM_month                                                   12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RsM_jan
       Cumulative daily solid precipitation for each January

     ◇ RsM_feb
       Cumulative daily solid precipitation for each February

     ◇ RsM_mar
       Cumulative daily solid precipitation for each March

     ◇ RsM_apr
       Cumulative daily solid precipitation for each April

     ◇ RsM_may
       Cumulative daily solid precipitation for each May

     ◇ RsM_jun
       Cumulative daily solid precipitation for each June

     ◇ RsM_jul
       Cumulative daily solid precipitation for each July

     ◇ RsM_aug
       Cumulative daily solid precipitation for each August

     ◇ RsM_sep
       Cumulative daily solid precipitation for each September

     ◇ RsM_oct
       Cumulative daily solid precipitation for each October

     ◇ RsM_nov
       Cumulative daily solid precipitation for each November

     ◇ RsM_dec
       Cumulative daily solid precipitation for each December

     phenomenon ─ snow
         season ─ by month
           form ─ series
           unit ─ mm
          input ─ RsJ [mm]

            ╷
            ├── nansum_strict(RsJ)
            │   └─ Sum
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RsM

  ──────────────────────────────────────────────────────────────────────────
  v3.0   precipitation/snow/series/RsM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ff7645b97f972fd9b37c8a220d93901dd9340e35</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RsM_month                                                   12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RsM_jan
       Cumul des précipitations solides journalières de chaque janvier

     ◇ RsM_feb
       Cumul des précipitations solides journalières de chaque février

     ◇ RsM_mar
       Cumul des précipitations solides journalières de chaque mars

     ◇ RsM_apr
       Cumul des précipitations solides journalières de chaque avril

     ◇ RsM_may
       Cumul des précipitations solides journalières de chaque mai

     ◇ RsM_jun
       Cumul des précipitations solides journalières de chaque juin

     ◇ RsM_jul
       Cumul des précipitations solides journalières de chaque juillet

     ◇ RsM_aug
       Cumul des précipitations solides journalières de chaque août

     ◇ RsM_sep
       Cumul des précipitations solides journalières de chaque septembre

     ◇ RsM_oct
       Cumul des précipitations solides journalières de chaque octobre

     ◇ RsM_nov
       Cumul des précipitations solides journalières de chaque novembre

     ◇ RsM_dec
       Cumul des précipitations solides journalières de chaque décembre

      phénomène ─ neige
         saison ─ par mois
          forme ─ série
          unité ─ mm
         entrée ─ RsJ [mm]

            ╷
            ├── nansum_strict(RsJ)
            │   └─ Somme
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RsM

  ──────────────────────────────────────────────────────────────────────────
  v3.0   precipitation/snow/series/RsM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ff7645b97f972fd9b37c8a220d93901dd9340e35</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RsM_jan"><code>RsM_jan</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each January</span><span lang="fr">Cumul des précipitations solides journalières de chaque janvier</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_feb"><code>RsM_feb</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each February</span><span lang="fr">Cumul des précipitations solides journalières de chaque février</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_mar"><code>RsM_mar</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each March</span><span lang="fr">Cumul des précipitations solides journalières de chaque mars</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_apr"><code>RsM_apr</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each April</span><span lang="fr">Cumul des précipitations solides journalières de chaque avril</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_may"><code>RsM_may</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each May</span><span lang="fr">Cumul des précipitations solides journalières de chaque mai</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_jun"><code>RsM_jun</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each June</span><span lang="fr">Cumul des précipitations solides journalières de chaque juin</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_jul"><code>RsM_jul</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each July</span><span lang="fr">Cumul des précipitations solides journalières de chaque juillet</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_aug"><code>RsM_aug</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each August</span><span lang="fr">Cumul des précipitations solides journalières de chaque août</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_sep"><code>RsM_sep</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each September</span><span lang="fr">Cumul des précipitations solides journalières de chaque septembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_oct"><code>RsM_oct</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each October</span><span lang="fr">Cumul des précipitations solides journalières de chaque octobre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_nov"><code>RsM_nov</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each November</span><span lang="fr">Cumul des précipitations solides journalières de chaque novembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsM_dec"><code>RsM_dec</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation for each December</span><span lang="fr">Cumul des précipitations solides journalières de chaque décembre</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/series/RsM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
