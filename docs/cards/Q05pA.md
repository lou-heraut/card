---
hide:
  - toc
---

# `Q05pA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q05pA             Daily flow exceeded 95 % of the time within the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual flow with an exceedance probability of 95 % (5th percentile)

     phenomenon ─ low flows
         season ─ annual
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the exceedance probability of 95 %
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 01-01 to 12-31
            ▼
           Q05pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/Q05pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:b4aae34c1f9d06d24077de22eda9b434983a32dd</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q05pA                Débit journalier dépassé 95 % du temps de l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit annuel avec une probabilité de dépassement de 95 % (centile 5 %)

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 95 %
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-01 au 31-12
            ▼
           Q05pA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/Q05pA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:b4aae34c1f9d06d24077de22eda9b434983a32dd</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q05pA"><code>Q05pA</code></a></dt><dd><span lang="en">Daily flow exceeded 95 % of the time within the year</span><span lang="fr">Débit journalier dépassé 95 % du temps de l'année</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/Q05pA.yaml) &middot; [back to the catalogue](../catalogue.md)
