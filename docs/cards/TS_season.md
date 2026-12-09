---
hide:
  - toc
---

# `TS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  TS_season                                                    4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ TS_DJF
       Annual winter temperatures
       Months of December, January, and February

     ◇ TS_MAM
       Annual spring temperatures
       Months of March, April, and May

     ◇ TS_JJA
       Annual summer temperatures
       Months of June, July, and August

     ◇ TS_SON
       Annual autumn temperatures
       Months of September, October, and November

     phenomenon ─ mean temperatures
         season ─ by season
           form ─ series
           unit ─ °C
          input ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Mean
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           TS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/series/TS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:8464bfbddc5cef940f297ce3835e0751d190fa21</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  TS_season                                                    4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ TS_DJF
       Températures hivernales annuelles
       Mois de décembre, janvier et février

     ◇ TS_MAM
       Températures printanières annuelles
       Mois de mars, avril et mai

     ◇ TS_JJA
       Températures estivales annuelles
       Mois de juin, juillet et août

     ◇ TS_SON
       Températures automnales annuelles
       Mois de septembre, octobre et novembre

      phénomène ─ températures moyennes
         saison ─ par saison
          forme ─ série
          unité ─ °C
         entrée ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Moyenne
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           TS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/series/TS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:8464bfbddc5cef940f297ce3835e0751d190fa21</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#TS_DJF"><code>TS_DJF</code></a></dt><dd><span lang="en">Annual winter temperatures</span><span lang="fr">Températures hivernales annuelles</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TS_MAM"><code>TS_MAM</code></a></dt><dd><span lang="en">Annual spring temperatures</span><span lang="fr">Températures printanières annuelles</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TS_JJA"><code>TS_JJA</code></a></dt><dd><span lang="en">Annual summer temperatures</span><span lang="fr">Températures estivales annuelles</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TS_SON"><code>TS_SON</code></a></dt><dd><span lang="en">Annual autumn temperatures</span><span lang="fr">Températures automnales annuelles</span><span class="u">°C</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/temperature/mean-temperatures/series/TS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
