---
hide:
  - toc
---

# `RsS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RsS_season                                                   4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RsS_DJF
       Cumulative daily solid precipitation of each winter
       Months of December, January, and February

     ◇ RsS_MAM
       Cumulative daily solid precipitation of each spring
       Months of March, April, and May

     ◇ RsS_JJA
       Cumulative daily solid precipitation of each summer
       Months of June, July, and August

     ◇ RsS_SON
       Cumulative daily solid precipitation of each autumn
       Months of September, October, and November

     phenomenon ─ snow
         season ─ by season
           form ─ series
           unit ─ mm
          input ─ RsJ [mm]

            ╷
            ├── nansum_strict(RsJ)
            │   └─ Sum
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RsS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/RsS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:f7caf8441872ef48e098e878c0572c44cf3f0f35</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RsS_season                                                   4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ RsS_DJF
       Cumul des précipitations solides journalières de chaque hiver
       Mois de décembre, janvier et février

     ◇ RsS_MAM
       Cumul des précipitations solides journalières de chaque printemps
       Mois de mars, avril et mai

     ◇ RsS_JJA
       Cumul des précipitations solides journalières de chaque été
       Mois de juin, juillet et août

     ◇ RsS_SON
       Cumul des précipitations solides journalières de chaque automne
       Mois de septembre, octobre et novembre

      phénomène ─ neige
         saison ─ par saison
          forme ─ série
          unité ─ mm
         entrée ─ RsJ [mm]

            ╷
            ├── nansum_strict(RsJ)
            │   └─ Somme
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RsS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/RsS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:f7caf8441872ef48e098e878c0572c44cf3f0f35</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RsS_DJF"><code>RsS_DJF</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation of each winter</span><span lang="fr">Cumul des précipitations solides journalières de chaque hiver</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsS_MAM"><code>RsS_MAM</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation of each spring</span><span lang="fr">Cumul des précipitations solides journalières de chaque printemps</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsS_JJA"><code>RsS_JJA</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation of each summer</span><span lang="fr">Cumul des précipitations solides journalières de chaque été</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#RsS_SON"><code>RsS_SON</code></a></dt><dd><span lang="en">Cumulative daily solid precipitation of each autumn</span><span lang="fr">Cumul des précipitations solides journalières de chaque automne</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/series/RsS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
