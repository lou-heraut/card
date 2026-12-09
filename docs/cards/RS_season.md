---
hide:
  - toc
---

# `RS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RS_season                                                    4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RS_DJF
       Cumulative daily precipitation of each winter
       Months of December, January, and February

     ◇ RS_MAM
       Cumulative daily precipitation of each spring
       Months of March, April, and May

     ◇ RS_JJA
       Cumulative daily precipitation of each summer
       Months of June, July, and August

     ◇ RS_SON
       Cumulative daily precipitation of each autumn
       Months of September, October, and November

     phenomenon ─ mean precipitation
         season ─ by season
           form ─ series
           unit ─ mm
          input ─ RJ [mm]

            ╷
            ├── nansum_strict(RJ)
            │   └─ Sum
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d37b2f2b0a8968dca267dce2b6ac42a633c02d94</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RS_season                                                    4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RS_DJF
       Cumul des précipitations journalières de chaque hiver
       Mois de décembre, janvier et février

     ◇ RS_MAM
       Cumul des précipitations journalières de chaque printemps
       Mois de mars, avril et mai

     ◇ RS_JJA
       Cumul des précipitations journalières de chaque été
       Mois de juin, juillet et août

     ◇ RS_SON
       Cumul des précipitations journalières de chaque automne
       Mois de septembre, octobre et novembre

      phénomène ─ précipitations moyennes
         saison ─ par saison
          forme ─ série
          unité ─ mm
         entrée ─ RJ [mm]

            ╷
            ├── nansum_strict(RJ)
            │   └─ Somme
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d37b2f2b0a8968dca267dce2b6ac42a633c02d94</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RS_DJF"><code>RS_DJF</code></a></dt><dd><span lang="en">Cumulative daily precipitation of each winter</span><span lang="fr">Cumul des précipitations journalières de chaque hiver</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RS_MAM"><code>RS_MAM</code></a></dt><dd><span lang="en">Cumulative daily precipitation of each spring</span><span lang="fr">Cumul des précipitations journalières de chaque printemps</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RS_JJA"><code>RS_JJA</code></a></dt><dd><span lang="en">Cumulative daily precipitation of each summer</span><span lang="fr">Cumul des précipitations journalières de chaque été</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RS_SON"><code>RS_SON</code></a></dt><dd><span lang="en">Cumulative daily precipitation of each autumn</span><span lang="fr">Cumul des précipitations journalières de chaque automne</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/series/RS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
