---
hide:
  - toc
---

# `Q25pA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q25pA                             Annual first quartile of daily flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual flow with an exceedance probability of 75 % (25th percentile)

     phenomenon ─ mean flows
         season ─ annual
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the exceedance probability of 75 %
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 01-01 to 12-31
            ▼
           Q25pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/Q25pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:487444bf81ee84492582c57ca3172de4cb4ccdac</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q25pA                   Premier quartile annuel des débits journaliers  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit annuel avec une probabilité de dépassement de 75 % (centile 25 %)

      phénomène ─ moyennes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 75 %
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-01 au 31-12
            ▼
           Q25pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/Q25pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:487444bf81ee84492582c57ca3172de4cb4ccdac</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q25pA"><code>Q25pA</code></a></dt><dd><span lang="en">Annual first quartile of daily flows</span><span lang="fr">Premier quartile annuel des débits journaliers</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/series/Q25pA.yaml) &middot; [back to the catalogue](../catalogue.md)
