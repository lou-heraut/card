---
hide:
  - toc
---

# `Q99pA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q99pA              Daily flow exceeded 1 % of the time within the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual flow with an exceedance probability of 1 % (99th percentile)

     phenomenon ─ high flows
         season ─ annual
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the exceedance probability of 1 %
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 01-01 to 12-31
            ▼
           Q99pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/Q99pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:73016926cbdf7ce00c01bdd72ac119ca10e95123</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q99pA                 Débit journalier dépassé 1 % du temps de l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit annuel avec une probabilité de dépassement de 1 % (centile 99 %)

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 1 %
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-01 au 31-12
            ▼
           Q99pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/Q99pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:73016926cbdf7ce00c01bdd72ac119ca10e95123</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q99pA"><code>Q99pA</code></a></dt><dd><span lang="en">Daily flow exceeded 1 % of the time within the year</span><span lang="fr">Débit journalier dépassé 1 % du temps de l'année</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/series/Q99pA.yaml) &middot; [back to the catalogue](../catalogue.md)
