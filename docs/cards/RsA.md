---
hide:
  - toc
---

# `RsA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RsA                                         Annual solid precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ snow
         season ─ annual
           form ─ series
           unit ─ mm
          input ─ RsJ [mm]

            ╷
            ├── nansum_strict(RsJ)
            │   └─ Sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           RsA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/RsA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:efb5e58078c60c69f7679cb7f0a20992a9ece55c</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RsA                            Cumul annuel des précipitations solides  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ neige
         saison ─ annuelle
          forme ─ série
          unité ─ mm
         entrée ─ RsJ [mm]

            ╷
            ├── nansum_strict(RsJ)
            │   └─ Somme
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           RsA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/RsA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:efb5e58078c60c69f7679cb7f0a20992a9ece55c</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RsA"><code>RsA</code></a></dt><dd><span lang="en">Annual solid precipitation</span><span lang="fr">Cumul annuel des précipitations solides</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/series/RsA.yaml) &middot; [back to the catalogue](../catalogue.md)
