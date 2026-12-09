---
hide:
  - toc
---

# `tQ3JXA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tQ3JXA      Date of the annual maximum of the 3-day mean of daily flow  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ high flows
         season ─ annual
           form ─ series
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 3-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q3J
            ╷
            ├── nanargmax(Q3J)
            │   └─ Date of the maximum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           tQ3JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/tQ3JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:81c32727991a514e62a47007047d2042cc071a96</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tQ3JXA       Date du maximum annuel de la moyenne sur 3 jours du débit  │
  │                                                              journalier  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ jour de l'année
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 3 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q3J
            ╷
            ├── nanargmax(Q3J)
            │   └─ Date du maximum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           tQ3JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/tQ3JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:81c32727991a514e62a47007047d2042cc071a96</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#tQ3JXA"><code>tQ3JXA</code></a></dt><dd><span lang="en">Date of the annual maximum of the 3-day mean of daily flow</span><span lang="fr">Date du maximum annuel de la moyenne sur 3 jours du débit journalier</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/series/tQ3JXA.yaml) &middot; [back to the catalogue](../catalogue.md)
