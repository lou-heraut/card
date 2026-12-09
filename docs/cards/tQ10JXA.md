---
hide:
  - toc
---

# `tQ10JXA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tQ10JXA    Date of the annual maximum of the 10-day mean of daily flow  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ high flows
         season ─ annual
           form ─ series
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q10J
            ╷
            ├── nanargmax(Q10J)
            │   └─ Date of the maximum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           tQ10JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/tQ10JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:a4ca244e86fccd807258b85aea29d73900be9e14</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tQ10JXA     Date du maximum annuel de la moyenne sur 10 jours du débit  │
  │                                                              journalier  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ jour de l'année
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q10J
            ╷
            ├── nanargmax(Q10J)
            │   └─ Date du maximum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           tQ10JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/tQ10JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:a4ca244e86fccd807258b85aea29d73900be9e14</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#tQ10JXA"><code>tQ10JXA</code></a></dt><dd><span lang="en">Date of the annual maximum of the 10-day mean of daily flow</span><span lang="fr">Date du maximum annuel de la moyenne sur 10 jours du débit journalier</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/series/tQ10JXA.yaml) &middot; [back to the catalogue](../catalogue.md)
