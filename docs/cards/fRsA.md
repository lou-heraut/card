---
hide:
  - toc
---

# `fRsA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRsA               Ratio of annual solid precipitation to total annual  │
  │                                                           precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ snow
         season ─ annual
           form ─ series
           unit ─ without unit
         inputs ─ RJ [mm], RsJ [mm]

            ╷
            ├── RA = nansum_strict(RJ)
            │   └─ Sum of total precipitation
            ├── RsA = nansum_strict(RsJ)
            │   └─ Sum of solid precipitation
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           RA, RsA
            ╷
            ├── ratio(RsA, RA)
            │   └─ Solid/total ratio
            │    ◦ One value per year
            ▼
           fRsA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/fRsA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:709326a637f812761746d87a7959a31f11c10c0d</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRsA                Ratio des précipitations annuelles solides sur les  │
  │                                        précipitations annuelles totales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ neige
         saison ─ annuelle
          forme ─ série
          unité ─ sans unité
        entrées ─ RJ [mm], RsJ [mm]

            ╷
            ├── RA = nansum_strict(RJ)
            │   └─ Somme des précipitations totales
            ├── RsA = nansum_strict(RsJ)
            │   └─ Somme des précipitations solides
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           RA, RsA
            ╷
            ├── ratio(RsA, RA)
            │   └─ Rapport solide/total
            │    ◦ Une valeur par année
            ▼
           fRsA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/snow/series/fRsA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:709326a637f812761746d87a7959a31f11c10c0d</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#fRsA"><code>fRsA</code></a></dt><dd><span lang="en">Ratio of annual solid precipitation to total annual precipitation</span><span lang="fr">Ratio des précipitations annuelles solides sur les précipitations annuelles totales</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/series/fRsA.yaml) &middot; [back to the catalogue](../catalogue.md)
