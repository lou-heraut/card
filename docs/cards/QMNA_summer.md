---
hide:
  - toc
---

# `QMNA_summer`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QMNA_summer                            Summer minimum of monthly flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ summer
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QM
            ╷
            ├── nanmin(QM)
            │   └─ Minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Partial window, from 05-01 to 11-30
            ▼
           QMNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v1.2   flow/low-flows/series/QMNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9bb71c53b92b53241ceb3aa05b8f3e9f8fcdd3a7</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QMNA_summer                        Minimum estival des débits mensuels  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ estivale
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QM
            ╷
            ├── nanmin(QM)
            │   └─ Minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Fenêtre partielle, du 01-05 au 30-11
            ▼
           QMNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v1.2   flow/low-flows/series/QMNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9bb71c53b92b53241ceb3aa05b8f3e9f8fcdd3a7</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#QMNA_summer"><code>QMNA_summer</code></a></dt><dd><span lang="en">Summer minimum of monthly flows</span><span lang="fr">Minimum estival des débits mensuels</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/QMNA_summer.yaml) &middot; [back to the catalogue](../catalogue.md)
