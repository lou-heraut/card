---
hide:
  - toc
---

# `mean-TS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-TS_season                                               4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-TS_DJF
       Inter-annual mean of winter mean temperatures (months of December,
       January and February)

     ◇ mean-TS_MAM
       Inter-annual mean of spring mean temperatures (months of March, April
       and May)

     ◇ mean-TS_JJA
       Inter-annual mean of summer mean temperatures (months of June, July and
       August)

     ◇ mean-TS_SON
       Inter-annual mean of fall mean temperatures (months of September,
       October and November)

     phenomenon ─ mean temperatures
         season ─ by season
           form ─ scalar
           unit ─ °C
          input ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Average
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           TS
            ╷
            ├── mean-TS_DJF = nanmean(TS_DJF)
            │   └─ Inter-annual mean
            ├── mean-TS_MAM = nanmean(TS_MAM)
            │   └─ Inter-annual mean
            ├── mean-TS_JJA = nanmean(TS_JJA)
            │   └─ Inter-annual mean
            ├── mean-TS_SON = nanmean(TS_SON)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-TS_DJF, mean-TS_MAM, mean-TS_JJA, mean-TS_SON

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/scalar/mean-TS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:a23dbe68e8585292348b16d6c083130f36104df1</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-TS_season                                               4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-TS_DJF
       Moyenne inter-annuelle des températures moyennes d'hiver
       Mois de décembre, janvier et février

     ◇ mean-TS_MAM
       Moyenne inter-annuelle des températures moyennes de printemps
       Mois de mars, avril et mai

     ◇ mean-TS_JJA
       Moyenne inter-annuelle des températures moyennes d'été
       Mois de juin, juillet et août

     ◇ mean-TS_SON
       Moyenne inter-annuelle des températures moyennes d'automne
       Mois de septembre, octobre et novembre

      phénomène ─ températures moyennes
         saison ─ par saison
          forme ─ scalaire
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
            ╷
            ├── mean-TS_DJF = nanmean(TS_DJF)
            │   └─ Moyenne inter-annuelle
            ├── mean-TS_MAM = nanmean(TS_MAM)
            │   └─ Moyenne inter-annuelle
            ├── mean-TS_JJA = nanmean(TS_JJA)
            │   └─ Moyenne inter-annuelle
            ├── mean-TS_SON = nanmean(TS_SON)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-TS_DJF, mean-TS_MAM, mean-TS_JJA, mean-TS_SON

  ──────────────────────────────────────────────────────────────────────────
  v2.0   temperature/mean-temperatures/scalar/mean-TS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:a23dbe68e8585292348b16d6c083130f36104df1</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#mean-TS_DJF"><code>mean-TS_DJF</code></a></dt><dd><span lang="en">Inter-annual mean of winter mean temperatures (months of December, January and February)</span><span lang="fr">Moyenne inter-annuelle des températures moyennes d'hiver</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TS_MAM"><code>mean-TS_MAM</code></a></dt><dd><span lang="en">Inter-annual mean of spring mean temperatures (months of March, April and May)</span><span lang="fr">Moyenne inter-annuelle des températures moyennes de printemps</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TS_JJA"><code>mean-TS_JJA</code></a></dt><dd><span lang="en">Inter-annual mean of summer mean temperatures (months of June, July and August)</span><span lang="fr">Moyenne inter-annuelle des températures moyennes d'été</span><span class="u">°C</span></dd><dt><a href="../../catalogue/#mean-TS_SON"><code>mean-TS_SON</code></a></dt><dd><span lang="en">Inter-annual mean of fall mean temperatures (months of September, October and November)</span><span lang="fr">Moyenne inter-annuelle des températures moyennes d'automne</span><span class="u">°C</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/temperature/mean-temperatures/scalar/mean-TS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
