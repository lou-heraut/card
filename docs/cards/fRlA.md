---
hide:
  - toc
---

# `fRlA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRlA              Ratio of annual liquid precipitation to total annual  │
  │                                                           precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ snow
         season ─ annual
           form ─ series
           unit ─ without unit
         inputs ─ RJ [mm], RlJ [mm]

            ╷
            ├── RA = nansum_strict(RJ)
            │   └─ Sum of total precipitation
            ├── RlA = nansum_strict(RlJ)
            │   └─ Sum of liquid precipitation
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           RA, RlA
            ╷
            ├── ratio(RlA, RA)
            │   └─ Liquid/total ratio
            │    ◦ One value per year
            ▼
           fRlA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/fRlA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:dea7c7d65747852db2eb22ff7abf52278528dca8</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRlA               Ratio des précipitations annuelles liquides sur les  │
  │                                        précipitations annuelles totales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ neige
         saison ─ annuelle
          forme ─ série
          unité ─ sans unité
        entrées ─ RJ [mm], RlJ [mm]

            ╷
            ├── RA = nansum_strict(RJ)
            │   └─ Somme des précipitations totales
            ├── RlA = nansum_strict(RlJ)
            │   └─ Somme des précipitations liquides
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           RA, RlA
            ╷
            ├── ratio(RlA, RA)
            │   └─ Rapport liquide/total
            │    ◦ Une valeur par année
            ▼
           fRlA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/fRlA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:dea7c7d65747852db2eb22ff7abf52278528dca8</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#fRlA"><code>fRlA</code></a></dt><dd><span lang="en">Ratio of annual liquid precipitation to total annual precipitation</span><span lang="fr">Ratio des précipitations annuelles liquides sur les précipitations annuelles totales</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/series/fRlA.yaml) &middot; [back to the catalogue](../catalogue.md)
