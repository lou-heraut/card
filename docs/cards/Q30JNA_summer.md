---
hide:
  - toc
---

# `Q30JNA_summer`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q30JNA_summer            Summer minimum of 30-day mean daily discharge  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ summer
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 30-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q30J
            ╷
            ├── nanmin(Q30J)
            │   └─ Minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Partial window, from 05-01 to 11-30
            ▼
           Q30JNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/Q30JNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:99db7a59f3cbf6f9f47a45adfadd86b31ed4190b</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q30JNA_summer      Minimum estival de la moyenne sur 30 jours du débit  │
  │                                                              journalier  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ estivale
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 30 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q30J
            ╷
            ├── nanmin(Q30J)
            │   └─ Minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Fenêtre partielle, du 01-05 au 30-11
            ▼
           Q30JNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/Q30JNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:99db7a59f3cbf6f9f47a45adfadd86b31ed4190b</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q30JNA_summer"><code>Q30JNA_summer</code></a></dt><dd><span lang="en">Summer minimum of 30-day mean daily discharge</span><span lang="fr">Minimum estival de la moyenne sur 30 jours du débit journalier</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/Q30JNA_summer.yaml) &middot; [back to the catalogue](../catalogue.md)
