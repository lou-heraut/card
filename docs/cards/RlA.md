---
hide:
  - toc
---

# `RlA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RlA                                        Annual liquid precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ mean precipitation
         season ─ annual
           form ─ series
           unit ─ mm
          input ─ RlJ [mm]

            ╷
            ├── nansum_strict(RlJ)
            │   └─ Sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           RlA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RlA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:cbcac0266a93ee9d779d1d9f29aee2e71a939a8d</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RlA                           Cumul annuel des précipitations liquides  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ précipitations moyennes
         saison ─ annuelle
          forme ─ série
          unité ─ mm
         entrée ─ RlJ [mm]

            ╷
            ├── nansum_strict(RlJ)
            │   └─ Somme
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           RlA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/mean-precipitation/series/RlA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:cbcac0266a93ee9d779d1d9f29aee2e71a939a8d</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RlA"><code>RlA</code></a></dt><dd><span lang="en">Annual liquid precipitation</span><span lang="fr">Cumul annuel des précipitations liquides</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/mean-precipitation/series/RlA.yaml) &middot; [back to the catalogue](../catalogue.md)
