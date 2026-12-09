---
hide:
  - toc
---

# `mean-QS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-QS_season                                               4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-QS_DJF
       Inter-annual mean of winter mean daily flows (months of December,
       January and February)

     ◇ mean-QS_MAM
       Inter-annual mean of spring mean daily flows (months of March, April
       and May)

     ◇ mean-QS_JJA
       Inter-annual mean of summer mean daily flows (months of June, July and
       August)

     ◇ mean-QS_SON
       Inter-annual mean of fall mean daily flows (months of September,
       October and November)

     phenomenon ─ mean flows
         season ─ by season
           form ─ scalar
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QS
            ╷
            ├── mean-QS_DJF = nanmean(QS_DJF)
            │   └─ Inter-annual mean
            ├── mean-QS_MAM = nanmean(QS_MAM)
            │   └─ Inter-annual mean
            ├── mean-QS_JJA = nanmean(QS_JJA)
            │   └─ Inter-annual mean
            ├── mean-QS_SON = nanmean(QS_SON)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-QS_DJF, mean-QS_MAM, mean-QS_JJA, mean-QS_SON

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/scalar/mean-QS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:89d8e38ece634632ea062a7becb8c3fb63583a4b</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-QS_season                                               4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ mean-QS_DJF
       Moyenne inter-annuelle des débits moyens journaliers d'hiver
       Mois de décembre, janvier et février

     ◇ mean-QS_MAM
       Moyenne inter-annuelle des débits moyens journaliers de printemps
       Mois de mars, avril et mai

     ◇ mean-QS_JJA
       Moyenne inter-annuelle des débits moyens journaliers d'été
       Mois de juin, juillet et août

     ◇ mean-QS_SON
       Moyenne inter-annuelle des débits moyens journaliers d'automne
       Mois de septembre, octobre et novembre

      phénomène ─ moyennes eaux
         saison ─ par saison
          forme ─ scalaire
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QS
            ╷
            ├── mean-QS_DJF = nanmean(QS_DJF)
            │   └─ Moyenne inter-annuelle
            ├── mean-QS_MAM = nanmean(QS_MAM)
            │   └─ Moyenne inter-annuelle
            ├── mean-QS_JJA = nanmean(QS_JJA)
            │   └─ Moyenne inter-annuelle
            ├── mean-QS_SON = nanmean(QS_SON)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-QS_DJF, mean-QS_MAM, mean-QS_JJA, mean-QS_SON

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/scalar/mean-QS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:89d8e38ece634632ea062a7becb8c3fb63583a4b</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#mean-QS_DJF"><code>mean-QS_DJF</code></a></dt><dd><span lang="en">Inter-annual mean of winter mean daily flows (months of December, January and February)</span><span lang="fr">Moyenne inter-annuelle des débits moyens journaliers d'hiver</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#mean-QS_MAM"><code>mean-QS_MAM</code></a></dt><dd><span lang="en">Inter-annual mean of spring mean daily flows (months of March, April and May)</span><span lang="fr">Moyenne inter-annuelle des débits moyens journaliers de printemps</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#mean-QS_JJA"><code>mean-QS_JJA</code></a></dt><dd><span lang="en">Inter-annual mean of summer mean daily flows (months of June, July and August)</span><span lang="fr">Moyenne inter-annuelle des débits moyens journaliers d'été</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#mean-QS_SON"><code>mean-QS_SON</code></a></dt><dd><span lang="en">Inter-annual mean of fall mean daily flows (months of September, October and November)</span><span lang="fr">Moyenne inter-annuelle des débits moyens journaliers d'automne</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/scalar/mean-QS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
