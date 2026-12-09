---
hide:
  - toc
---

# `RlS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RlS_season                                                   4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RlS_DJF
       Cumulative daily liquid precipitation of each winter
       Months of December, January, and February

     ◇ RlS_MAM
       Cumulative daily liquid precipitation of each spring
       Months of March, April, and May

     ◇ RlS_JJA
       Cumulative daily liquid precipitation of each summer
       Months of June, July, and August

     ◇ RlS_SON
       Cumulative daily liquid precipitation of each autumn
       Months of September, October, and November

     phenomenon ─ mean precipitation
         season ─ by season
           form ─ series
           unit ─ mm
          input ─ RlJ [mm]

            ╷
            ├── nansum_strict(RlJ)
            │   └─ Sum
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RlS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RlS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:17ecfe8527d1106e6f0fd00d8b69f9e99fa849bb</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RlS_season                                                   4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RlS_DJF
       Cumul des précipitations liquides journalières de chaque hiver
       Mois de décembre, janvier et février

     ◇ RlS_MAM
       Cumul des précipitations liquides journalières de chaque printemps
       Mois de mars, avril et mai

     ◇ RlS_JJA
       Cumul des précipitations liquides journalières de chaque été
       Mois de juin, juillet et août

     ◇ RlS_SON
       Cumul des précipitations liquides journalières de chaque automne
       Mois de septembre, octobre et novembre

      phénomène ─ précipitations moyennes
         saison ─ par saison
          forme ─ série
          unité ─ mm
         entrée ─ RlJ [mm]

            ╷
            ├── nansum_strict(RlJ)
            │   └─ Somme
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RlS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RlS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:17ecfe8527d1106e6f0fd00d8b69f9e99fa849bb</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RlS_DJF"><code>RlS_DJF</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation of each winter</span><span lang="fr">Cumul des précipitations liquides journalières de chaque hiver</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlS_MAM"><code>RlS_MAM</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation of each spring</span><span lang="fr">Cumul des précipitations liquides journalières de chaque printemps</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlS_JJA"><code>RlS_JJA</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation of each summer</span><span lang="fr">Cumul des précipitations liquides journalières de chaque été</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RlS_SON"><code>RlS_SON</code></a></dt><dd><span lang="en">Cumulative daily liquid precipitation of each autumn</span><span lang="fr">Cumul des précipitations liquides journalières de chaque automne</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/series/RlS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
