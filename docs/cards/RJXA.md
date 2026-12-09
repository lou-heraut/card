---
hide:
  - toc
---

# `RJXA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RJXA                             Annual maximum of daily precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ heavy rain
         season ─ annual
           form ─ series
           unit ─ mm
          input ─ RJ [mm]

            ╷
            ├── nanmax(RJ)
            │   └─ Maximum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           RJXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/RJXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:cf5debb0d5f6a19ebba78892385515e2b3a00a51</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RJXA                    Maximum annuel des précipitations journalières  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ pluies fortes
         saison ─ annuelle
          forme ─ série
          unité ─ mm
         entrée ─ RJ [mm]

            ╷
            ├── nanmax(RJ)
            │   └─ Maximum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           RJXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/RJXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:cf5debb0d5f6a19ebba78892385515e2b3a00a51</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RJXA"><code>RJXA</code></a></dt><dd><span lang="en">Annual maximum of daily precipitation</span><span lang="fr">Maximum annuel des précipitations journalières</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/heavy-rain/series/RJXA.yaml) &middot; [back to the catalogue](../catalogue.md)
