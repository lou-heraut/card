---
hide:
  - toc
---

# `mean-RM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-RM_month                                               12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-RM_jan
       Inter-annual mean of January total precipitation

     ◇ mean-RM_feb
       Inter-annual mean of February total precipitation

     ◇ mean-RM_mar
       Inter-annual mean of March total precipitation

     ◇ mean-RM_apr
       Inter-annual mean of April total precipitation

     ◇ mean-RM_may
       Inter-annual mean of May total precipitation

     ◇ mean-RM_jun
       Inter-annual mean of June total precipitation

     ◇ mean-RM_jul
       Inter-annual mean of July total precipitation

     ◇ mean-RM_aug
       Inter-annual mean of August total precipitation

     ◇ mean-RM_sep
       Inter-annual mean of September total precipitation

     ◇ mean-RM_oct
       Inter-annual mean of October total precipitation

     ◇ mean-RM_nov
       Inter-annual mean of November total precipitation

     ◇ mean-RM_dec
       Inter-annual mean of December total precipitation

     phenomenon ─ mean precipitation
         season ─ by month
           form ─ scalar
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
            ╷
            ├── mean-RM_jan = nanmean(RM_jan)
            │   └─ Inter-annual mean
            ├── mean-RM_feb = nanmean(RM_feb)
            │   └─ Inter-annual mean
            ├── mean-RM_mar = nanmean(RM_mar)
            │   └─ Inter-annual mean
            ├── mean-RM_apr = nanmean(RM_apr)
            │   └─ Inter-annual mean
            ├── mean-RM_may = nanmean(RM_may)
            │   └─ Inter-annual mean
            ├── mean-RM_jun = nanmean(RM_jun)
            │   └─ Inter-annual mean
            ├── mean-RM_jul = nanmean(RM_jul)
            │   └─ Inter-annual mean
            ├── mean-RM_aug = nanmean(RM_aug)
            │   └─ Inter-annual mean
            ├── mean-RM_sep = nanmean(RM_sep)
            │   └─ Inter-annual mean
            ├── mean-RM_oct = nanmean(RM_oct)
            │   └─ Inter-annual mean
            ├── mean-RM_nov = nanmean(RM_nov)
            │   └─ Inter-annual mean
            ├── mean-RM_dec = nanmean(RM_dec)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-RM_jan, mean-RM_feb, mean-RM_mar, mean-RM_apr, mean-RM_may,
           mean-RM_jun, mean-RM_jul, mean-RM_aug, mean-RM_sep, mean-RM_oct,
           mean-RM_nov, mean-RM_dec

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/scalar/mean-RM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d02fe51a05aafad14e78818396b0b8ef34497989</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-RM_month                                               12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-RM_jan
       Moyenne inter-annuelle des précipitations totales de janvier

     ◇ mean-RM_feb
       Moyenne inter-annuelle des précipitations totales de février

     ◇ mean-RM_mar
       Moyenne inter-annuelle des précipitations totales de mars

     ◇ mean-RM_apr
       Moyenne inter-annuelle des précipitations totales d'avril

     ◇ mean-RM_may
       Moyenne inter-annuelle des précipitations totales de mai

     ◇ mean-RM_jun
       Moyenne inter-annuelle des précipitations totales de juin

     ◇ mean-RM_jul
       Moyenne inter-annuelle des précipitations totales de juillet

     ◇ mean-RM_aug
       Moyenne inter-annuelle des précipitations totales d'août

     ◇ mean-RM_sep
       Moyenne inter-annuelle des précipitations totales de septembre

     ◇ mean-RM_oct
       Moyenne inter-annuelle des précipitations totales d'octobre

     ◇ mean-RM_nov
       Moyenne inter-annuelle des précipitations totales de novembre

     ◇ mean-RM_dec
       Moyenne inter-annuelle des précipitations totales de décembre

      phénomène ─ précipitations moyennes
         saison ─ par mois
          forme ─ scalaire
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
            ╷
            ├── mean-RM_jan = nanmean(RM_jan)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_feb = nanmean(RM_feb)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_mar = nanmean(RM_mar)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_apr = nanmean(RM_apr)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_may = nanmean(RM_may)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_jun = nanmean(RM_jun)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_jul = nanmean(RM_jul)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_aug = nanmean(RM_aug)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_sep = nanmean(RM_sep)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_oct = nanmean(RM_oct)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_nov = nanmean(RM_nov)
            │   └─ Moyenne inter-annuelle
            ├── mean-RM_dec = nanmean(RM_dec)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-RM_jan, mean-RM_feb, mean-RM_mar, mean-RM_apr, mean-RM_may,
           mean-RM_jun, mean-RM_jul, mean-RM_aug, mean-RM_sep, mean-RM_oct,
           mean-RM_nov, mean-RM_dec

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/scalar/mean-RM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d02fe51a05aafad14e78818396b0b8ef34497989</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#mean-RM_jan"><code>mean-RM_jan</code></a></dt><dd><span lang="en">Inter-annual mean of January total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de janvier</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_feb"><code>mean-RM_feb</code></a></dt><dd><span lang="en">Inter-annual mean of February total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de février</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_mar"><code>mean-RM_mar</code></a></dt><dd><span lang="en">Inter-annual mean of March total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de mars</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_apr"><code>mean-RM_apr</code></a></dt><dd><span lang="en">Inter-annual mean of April total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales d'avril</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_may"><code>mean-RM_may</code></a></dt><dd><span lang="en">Inter-annual mean of May total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de mai</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_jun"><code>mean-RM_jun</code></a></dt><dd><span lang="en">Inter-annual mean of June total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de juin</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_jul"><code>mean-RM_jul</code></a></dt><dd><span lang="en">Inter-annual mean of July total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de juillet</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_aug"><code>mean-RM_aug</code></a></dt><dd><span lang="en">Inter-annual mean of August total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales d'août</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_sep"><code>mean-RM_sep</code></a></dt><dd><span lang="en">Inter-annual mean of September total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de septembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_oct"><code>mean-RM_oct</code></a></dt><dd><span lang="en">Inter-annual mean of October total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales d'octobre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_nov"><code>mean-RM_nov</code></a></dt><dd><span lang="en">Inter-annual mean of November total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de novembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RM_dec"><code>mean-RM_dec</code></a></dt><dd><span lang="en">Inter-annual mean of December total precipitation</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de décembre</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/scalar/mean-RM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
