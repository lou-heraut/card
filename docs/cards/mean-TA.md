---
hide:
  - toc
---

# `mean-TA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-TA               Inter-annual mean of the annual mean temperature  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ mean temperatures
         season ─ annual
           form ─ scalar
           unit ─ °C
          input ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Mean
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           TA
            ╷
            ├── nanmean(TA)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-TA

  ──────────────────────────────────────────────────────────────────────────
  v1.2   temperature/mean-temperatures/scalar/mean-TA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4bd14b490b7cc723fffc39f99ad5a0162982f933</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  mean-TA      Moyenne inter-annuelle de la température moyenne annuelle  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ températures moyennes
         saison ─ annuelle
          forme ─ scalaire
          unité ─ °C
         entrée ─ TJ [°C]

            ╷
            ├── nanmean(TJ)
            │   └─ Moyenne
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           TA
            ╷
            ├── nanmean(TA)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-TA

  ──────────────────────────────────────────────────────────────────────────
  v1.2   temperature/mean-temperatures/scalar/mean-TA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4bd14b490b7cc723fffc39f99ad5a0162982f933</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#mean-TA"><code>mean-TA</code></a></dt><dd><span lang="en">Inter-annual mean of the annual mean temperature</span><span lang="fr">Moyenne inter-annuelle de la température moyenne annuelle</span><span class="u">°C</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/temperature/mean-temperatures/scalar/mean-TA.yaml) &middot; [back to the catalogue](../catalogue.md)
