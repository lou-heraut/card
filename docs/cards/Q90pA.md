---
hide:
  - toc
---

# `Q90pA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q90pA             Daily flow exceeded 10 % of the time within the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual flow with an exceedance probability of 10 % (90th percentile)

     phenomenon ─ high flows
         season ─ annual
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the exceedance probability of 10 %
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 01-01 to 12-31
            ▼
           Q90pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/Q90pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:65153fb70506508a6f9af1e60780f4284d3f0a33</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q90pA                Débit journalier dépassé 10 % du temps de l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit annuel avec une probabilité de dépassement de 10 % (centile 90 %)

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 10 %
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-01 au 31-12
            ▼
           Q90pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/Q90pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:65153fb70506508a6f9af1e60780f4284d3f0a33</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q90pA"><code>Q90pA</code></a></dt><dd><span lang="en">Daily flow exceeded 10 % of the time within the year</span><span lang="fr">Débit journalier dépassé 10 % du temps de l'année</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/series/Q90pA.yaml) &middot; [back to the catalogue](../catalogue.md)
