---
hide:
  - toc
---

# `TM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  TM_month                                                    12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ TM_jan
       Average daily temperatures for each January

     ◇ TM_feb
       Average daily temperatures for each February

     ◇ TM_mar
       Average daily temperatures for each March

     ◇ TM_apr
       Average daily temperatures for each April

     ◇ TM_may
       Average daily temperatures for each May

     ◇ TM_jun
       Average daily temperatures for each June

     ◇ TM_jul
       Average daily temperatures for each July

     ◇ TM_aug
       Average daily temperatures for each August

     ◇ TM_sep
       Average daily temperatures for each September

     ◇ TM_oct
       Average daily temperatures for each October

     ◇ TM_nov
       Average daily temperatures for each November

     ◇ TM_dec
       Average daily temperatures for each December

     phenomenon ─ mean temperatures
         season ─ by month
           form ─ series
           unit ─ °C
          input ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Mean
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           TM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/series/TM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:41e22294a6157dde636c3eb39576c51cf033019b</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  TM_month                                                    12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ TM_jan
       Moyenne des températures journalières de chaque janvier

     ◇ TM_feb
       Moyenne des températures journalières de chaque février

     ◇ TM_mar
       Moyenne des températures journalières de chaque mars

     ◇ TM_apr
       Moyenne des températures journalières de chaque avril

     ◇ TM_may
       Moyenne des températures journalières de chaque mai

     ◇ TM_jun
       Moyenne des températures journalières de chaque juin

     ◇ TM_jul
       Moyenne des températures journalières de chaque juillet

     ◇ TM_aug
       Moyenne des températures journalières de chaque août

     ◇ TM_sep
       Moyenne des températures journalières de chaque septembre

     ◇ TM_oct
       Moyenne des températures journalières de chaque octobre

     ◇ TM_nov
       Moyenne des températures journalières de chaque novembre

     ◇ TM_dec
       Moyenne des températures journalières de chaque décembre

      phénomène ─ températures moyennes
         saison ─ par mois
          forme ─ série
          unité ─ °C
         entrée ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Moyenne
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           TM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/series/TM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:41e22294a6157dde636c3eb39576c51cf033019b</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#TM_jan"><code>TM_jan</code></a></dt><dd><span lang="en">Average daily temperatures for each January</span><span lang="fr">Moyenne des températures journalières de chaque janvier</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_feb"><code>TM_feb</code></a></dt><dd><span lang="en">Average daily temperatures for each February</span><span lang="fr">Moyenne des températures journalières de chaque février</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_mar"><code>TM_mar</code></a></dt><dd><span lang="en">Average daily temperatures for each March</span><span lang="fr">Moyenne des températures journalières de chaque mars</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_apr"><code>TM_apr</code></a></dt><dd><span lang="en">Average daily temperatures for each April</span><span lang="fr">Moyenne des températures journalières de chaque avril</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_may"><code>TM_may</code></a></dt><dd><span lang="en">Average daily temperatures for each May</span><span lang="fr">Moyenne des températures journalières de chaque mai</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_jun"><code>TM_jun</code></a></dt><dd><span lang="en">Average daily temperatures for each June</span><span lang="fr">Moyenne des températures journalières de chaque juin</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_jul"><code>TM_jul</code></a></dt><dd><span lang="en">Average daily temperatures for each July</span><span lang="fr">Moyenne des températures journalières de chaque juillet</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_aug"><code>TM_aug</code></a></dt><dd><span lang="en">Average daily temperatures for each August</span><span lang="fr">Moyenne des températures journalières de chaque août</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_sep"><code>TM_sep</code></a></dt><dd><span lang="en">Average daily temperatures for each September</span><span lang="fr">Moyenne des températures journalières de chaque septembre</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_oct"><code>TM_oct</code></a></dt><dd><span lang="en">Average daily temperatures for each October</span><span lang="fr">Moyenne des températures journalières de chaque octobre</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_nov"><code>TM_nov</code></a></dt><dd><span lang="en">Average daily temperatures for each November</span><span lang="fr">Moyenne des températures journalières de chaque novembre</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#TM_dec"><code>TM_dec</code></a></dt><dd><span lang="en">Average daily temperatures for each December</span><span lang="fr">Moyenne des températures journalières de chaque décembre</span><span class="u">°C</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/temperature/mean-temperatures/series/TM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
