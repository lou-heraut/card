---
hide:
  - toc
---

# `mean-TM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-TM_month                                               12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-TM_jan
       Inter-annual mean of January mean temperatures

     ◇ mean-TM_feb
       Inter-annual mean of February mean temperatures

     ◇ mean-TM_mar
       Inter-annual mean of March mean temperatures

     ◇ mean-TM_apr
       Inter-annual mean of April mean temperatures

     ◇ mean-TM_may
       Inter-annual mean of May mean temperatures

     ◇ mean-TM_jun
       Inter-annual mean of June mean temperatures

     ◇ mean-TM_jul
       Inter-annual mean of July mean temperatures

     ◇ mean-TM_aug
       Inter-annual mean of August mean temperatures

     ◇ mean-TM_sep
       Inter-annual mean of September mean temperatures

     ◇ mean-TM_oct
       Inter-annual mean of October mean temperatures

     ◇ mean-TM_nov
       Inter-annual mean of November mean temperatures

     ◇ mean-TM_dec
       Inter-annual mean of December mean temperatures

     phenomenon ─ mean temperatures
         season ─ by month
           form ─ scalar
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
            ╷
            ├── mean-TM_jan = nanmean(TM_jan)
            │   └─ Inter-annual mean
            ├── mean-TM_feb = nanmean(TM_feb)
            │   └─ Inter-annual mean
            ├── mean-TM_mar = nanmean(TM_mar)
            │   └─ Inter-annual mean
            ├── mean-TM_apr = nanmean(TM_apr)
            │   └─ Inter-annual mean
            ├── mean-TM_may = nanmean(TM_may)
            │   └─ Inter-annual mean
            ├── mean-TM_jun = nanmean(TM_jun)
            │   └─ Inter-annual mean
            ├── mean-TM_jul = nanmean(TM_jul)
            │   └─ Inter-annual mean
            ├── mean-TM_aug = nanmean(TM_aug)
            │   └─ Inter-annual mean
            ├── mean-TM_sep = nanmean(TM_sep)
            │   └─ Inter-annual mean
            ├── mean-TM_oct = nanmean(TM_oct)
            │   └─ Inter-annual mean
            ├── mean-TM_nov = nanmean(TM_nov)
            │   └─ Inter-annual mean
            ├── mean-TM_dec = nanmean(TM_dec)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-TM_jan, mean-TM_feb, mean-TM_mar, mean-TM_apr, mean-TM_may,
           mean-TM_jun, mean-TM_jul, mean-TM_aug, mean-TM_sep, mean-TM_oct,
           mean-TM_nov, mean-TM_dec

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/scalar/mean-TM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:1e02fd0f07a353d20128b5227dd89101e958e648</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-TM_month                                               12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-TM_jan
       Moyenne inter-annuelle des températures moyennes de janvier

     ◇ mean-TM_feb
       Moyenne inter-annuelle des températures moyennes de février

     ◇ mean-TM_mar
       Moyenne inter-annuelle des températures moyennes de mars

     ◇ mean-TM_apr
       Moyenne inter-annuelle des températures moyennes d'avril

     ◇ mean-TM_may
       Moyenne inter-annuelle des températures moyennes de mai

     ◇ mean-TM_jun
       Moyenne inter-annuelle des températures moyennes de juin

     ◇ mean-TM_jul
       Moyenne inter-annuelle des températures moyennes de juillet

     ◇ mean-TM_aug
       Moyenne inter-annuelle des températures moyennes d'août

     ◇ mean-TM_sep
       Moyenne inter-annuelle des températures moyennes de septembre

     ◇ mean-TM_oct
       Moyenne inter-annuelle des températures moyennes d'octobre

     ◇ mean-TM_nov
       Moyenne inter-annuelle des températures moyennes de novembre

     ◇ mean-TM_dec
       Moyenne inter-annuelle des températures moyennes de décembre

      phénomène ─ températures moyennes
         saison ─ par mois
          forme ─ scalaire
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
            ╷
            ├── mean-TM_jan = nanmean(TM_jan)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_feb = nanmean(TM_feb)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_mar = nanmean(TM_mar)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_apr = nanmean(TM_apr)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_may = nanmean(TM_may)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_jun = nanmean(TM_jun)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_jul = nanmean(TM_jul)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_aug = nanmean(TM_aug)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_sep = nanmean(TM_sep)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_oct = nanmean(TM_oct)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_nov = nanmean(TM_nov)
            │   └─ Moyenne inter-annuelle
            ├── mean-TM_dec = nanmean(TM_dec)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-TM_jan, mean-TM_feb, mean-TM_mar, mean-TM_apr, mean-TM_may,
           mean-TM_jun, mean-TM_jul, mean-TM_aug, mean-TM_sep, mean-TM_oct,
           mean-TM_nov, mean-TM_dec

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/scalar/mean-TM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:1e02fd0f07a353d20128b5227dd89101e958e648</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#mean-TM_jan"><code>mean-TM_jan</code></a></dt><dd><span lang="en">Inter-annual mean of January mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de janvier</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_feb"><code>mean-TM_feb</code></a></dt><dd><span lang="en">Inter-annual mean of February mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de février</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_mar"><code>mean-TM_mar</code></a></dt><dd><span lang="en">Inter-annual mean of March mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de mars</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_apr"><code>mean-TM_apr</code></a></dt><dd><span lang="en">Inter-annual mean of April mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes d'avril</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_may"><code>mean-TM_may</code></a></dt><dd><span lang="en">Inter-annual mean of May mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de mai</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_jun"><code>mean-TM_jun</code></a></dt><dd><span lang="en">Inter-annual mean of June mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de juin</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_jul"><code>mean-TM_jul</code></a></dt><dd><span lang="en">Inter-annual mean of July mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de juillet</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_aug"><code>mean-TM_aug</code></a></dt><dd><span lang="en">Inter-annual mean of August mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes d'août</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_sep"><code>mean-TM_sep</code></a></dt><dd><span lang="en">Inter-annual mean of September mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de septembre</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_oct"><code>mean-TM_oct</code></a></dt><dd><span lang="en">Inter-annual mean of October mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes d'octobre</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_nov"><code>mean-TM_nov</code></a></dt><dd><span lang="en">Inter-annual mean of November mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de novembre</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TM_dec"><code>mean-TM_dec</code></a></dt><dd><span lang="en">Inter-annual mean of December mean temperatures</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de décembre</span><span class="u">°C</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/temperature/mean-temperatures/scalar/mean-TM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
