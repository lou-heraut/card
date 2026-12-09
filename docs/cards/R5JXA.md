---
hide:
  - toc
---

# `R5JXA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  R5JXA           Annual maximum of 5-day cumulative daily precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ heavy rain
         season ─ annual
           form ─ series
           unit ─ mm
          input ─ RJ [mm]

            ╷
            ├── rollsum_center(RJ)
            │   └─ 5-day centered moving sum
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           R5J
            ╷
            ├── nanmax(R5J)
            │   └─ Maximum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           R5JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/R5JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:38c501f00eeff38451ca21eb98518a1a30344c1c</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  R5JXA           Maximum annuel du cumul sur 5 jours des précipitations  │
  │                                                            journalières  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ pluies fortes
         saison ─ annuelle
          forme ─ série
          unité ─ mm
         entrée ─ RJ [mm]

            ╷
            ├── rollsum_center(RJ)
            │   └─ Somme mobile centrée sur 5 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           R5J
            ╷
            ├── nanmax(R5J)
            │   └─ Maximum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           R5JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/R5JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:38c501f00eeff38451ca21eb98518a1a30344c1c</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#R5JXA"><code>R5JXA</code></a></dt><dd><span lang="en">Annual maximum of 5-day cumulative daily precipitation</span><span lang="fr">Maximum annuel du cumul sur 5 jours des précipitations journalières</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/heavy-rain/series/R5JXA.yaml) &middot; [back to the catalogue](../catalogue.md)
