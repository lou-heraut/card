---
hide:
  - toc
---

# `fRs`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRs                              Ratio of solid to total precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ snow
         season ─ annual
           form ─ scalar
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
            ├── mean-RA = nanmean(RA)
            │   └─ Inter-annual mean
            ├── mean-RsA = nanmean(RsA)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-RA, mean-RsA
            ╷
            ├── ratio(mean-RsA, mean-RA)
            │   └─ Solid/total ratio
            │    ◦ No temporal aggregation
            ▼
           fRs

  ──────────────────────────────────────────────────────────────────────────
  v1.0   precipitation/snow/scalar/fRs.yaml
  https://archive.softwareheritage.org/swh:1:cnt:1b65fcf97a08c610a4df585dc965347fce5dd9e7</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRs      Rapport des précipitations solides aux précipitations totales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ neige
         saison ─ annuelle
          forme ─ scalaire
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
            ├── mean-RA = nanmean(RA)
            │   └─ Moyenne inter-annuelle
            ├── mean-RsA = nanmean(RsA)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-RA, mean-RsA
            ╷
            ├── ratio(mean-RsA, mean-RA)
            │   └─ Rapport solide/total
            │    ◦ Aucune agrégation temporelle
            ▼
           fRs

  ──────────────────────────────────────────────────────────────────────────
  v1.0   precipitation/snow/scalar/fRs.yaml
  https://archive.softwareheritage.org/swh:1:cnt:1b65fcf97a08c610a4df585dc965347fce5dd9e7</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#fRs"><code>fRs</code></a></dt><dd><span lang="en">Ratio of solid to total precipitation</span><span lang="fr">Rapport des précipitations solides aux précipitations totales</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/scalar/fRs.yaml) &middot; [back to the catalogue](../catalogue.md)
