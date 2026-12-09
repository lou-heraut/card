---
hide:
  - toc
---

# `Q95pA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q95pA              Daily flow exceeded 5 % of the time within the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual flow with an exceedance probability of 5 % (95th percentile)

     phenomenon ─ high flows
         season ─ annual
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the exceedance probability of 5 %
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 01-01 to 12-31
            ▼
           Q95pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/Q95pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:8cef1902e2abdd0f59a20f1f5a8edde01109b80a</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q95pA                 Débit journalier dépassé 5 % du temps de l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit annuel avec une probabilité de dépassement de 5 % (centile 95 %)

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 5 %
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-01 au 31-12
            ▼
           Q95pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/Q95pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:8cef1902e2abdd0f59a20f1f5a8edde01109b80a</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q95pA"><code>Q95pA</code></a></dt><dd><span lang="en">Daily flow exceeded 5 % of the time within the year</span><span lang="fr">Débit journalier dépassé 5 % du temps de l'année</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/series/Q95pA.yaml) &middot; [back to the catalogue](../catalogue.md)
