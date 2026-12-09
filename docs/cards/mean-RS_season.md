---
hide:
  - toc
---

# `mean-RS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-RS_season                                               4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-RS_DJF
       Inter-annual mean of winter total precipitation (months of December,
       January and February)

     ◇ mean-RS_MAM
       Inter-annual mean of spring total precipitation (months of March, April
       and May)

     ◇ mean-RS_JJA
       Inter-annual mean of summer total precipitation (months of June, July
       and August)

     ◇ mean-RS_SON
       Inter-annual mean of fall total precipitation (months of September,
       October and November)

     phenomenon ─ mean precipitation
         season ─ by season
           form ─ scalar
           unit ─ mm
          input ─ RJ [mm]

            ╷
            ├── nansum_strict(RJ)
            │   └─ Average
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           RS
            ╷
            ├── mean-RS_DJF = nanmean(RS_DJF)
            │   └─ Inter-annual mean
            ├── mean-RS_MAM = nanmean(RS_MAM)
            │   └─ Inter-annual mean
            ├── mean-RS_JJA = nanmean(RS_JJA)
            │   └─ Inter-annual mean
            ├── mean-RS_SON = nanmean(RS_SON)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-RS_DJF, mean-RS_MAM, mean-RS_JJA, mean-RS_SON

  ──────────────────────────────────────────────────────────────────────────
  v3.0   precipitation/mean-precipitation/scalar/mean-RS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:25f8a3a2155e12589fb1369902ac2d89ee3ae5c9</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-RS_season                                               4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-RS_DJF
       Moyenne inter-annuelle des précipitations totales d'hiver
       Mois de décembre, janvier et février

     ◇ mean-RS_MAM
       Moyenne inter-annuelle des précipitations totales de printemps
       Mois de mars, avril et mai

     ◇ mean-RS_JJA
       Moyenne inter-annuelle des précipitations totales d'été
       Mois de juin, juillet et août

     ◇ mean-RS_SON
       Moyenne inter-annuelle des précipitations totales d'automne
       Mois de septembre, octobre et novembre

      phénomène ─ précipitations moyennes
         saison ─ par saison
          forme ─ scalaire
          unité ─ mm
         entrée ─ RJ [mm]

            ╷
            ├── nansum_strict(RJ)
            │   └─ Moyenne
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           RS
            ╷
            ├── mean-RS_DJF = nanmean(RS_DJF)
            │   └─ Moyenne inter-annuelle
            ├── mean-RS_MAM = nanmean(RS_MAM)
            │   └─ Moyenne inter-annuelle
            ├── mean-RS_JJA = nanmean(RS_JJA)
            │   └─ Moyenne inter-annuelle
            ├── mean-RS_SON = nanmean(RS_SON)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-RS_DJF, mean-RS_MAM, mean-RS_JJA, mean-RS_SON

  ──────────────────────────────────────────────────────────────────────────
  v3.0   precipitation/mean-precipitation/scalar/mean-RS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:25f8a3a2155e12589fb1369902ac2d89ee3ae5c9</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#mean-RS_DJF"><code>mean-RS_DJF</code></a></dt><dd><span lang="en">Inter-annual mean of winter total precipitation (months of December, January and February)</span><span lang="fr">Moyenne inter-annuelle des précipitations totales d'hiver</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RS_MAM"><code>mean-RS_MAM</code></a></dt><dd><span lang="en">Inter-annual mean of spring total precipitation (months of March, April and May)</span><span lang="fr">Moyenne inter-annuelle des précipitations totales de printemps</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RS_JJA"><code>mean-RS_JJA</code></a></dt><dd><span lang="en">Inter-annual mean of summer total precipitation (months of June, July and August)</span><span lang="fr">Moyenne inter-annuelle des précipitations totales d'été</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#mean-RS_SON"><code>mean-RS_SON</code></a></dt><dd><span lang="en">Inter-annual mean of fall total precipitation (months of September, October and November)</span><span lang="fr">Moyenne inter-annuelle des précipitations totales d'automne</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/scalar/mean-RS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
