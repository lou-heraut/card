---
hide:
  - toc
---

# `Rs_ratio`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Rs_ratio                         Ratio of solid to total precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ snow
         season ─ annual
           form ─ scalar
           unit ─ without unit
         inputs ─ R [mm], Rs [mm]

            ╷
            ├── RA = nansum_strict(R)
            │   └─ Sum of total precipitation
            ├── RAs = nansum_strict(Rs)
            │   └─ Sum of solid precipitation
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           RA, RAs
            ╷
            ├── mean-RA = nanmean(RA)
            │   └─ Inter-annual mean
            ├── mean-RAs = nanmean(RAs)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-RA, mean-RAs
            ╷
            ├── ratio(mean-RAs, mean-RA)
            │   └─ Solid/total ratio
            │    ◦ No temporal aggregation
            ▼
           Rs_ratio

  ──────────────────────────────────────────────────────────────────────────
  v1.0   precipitation/snow/scalar/Rs_ratio.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c61fb586adb86c5def5392a1a37c45beeb19b9b2</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Rs_ratio         Rapport des précipitations solides aux précipitations  │
  │                                                                 totales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ neige
         saison ─ annuelle
          forme ─ scalaire
          unité ─ sans unité
        entrées ─ R [mm], Rs [mm]

            ╷
            ├── RA = nansum_strict(R)
            │   └─ Somme des précipitations totales
            ├── RAs = nansum_strict(Rs)
            │   └─ Somme des précipitations solides
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           RA, RAs
            ╷
            ├── mean-RA = nanmean(RA)
            │   └─ Moyenne inter-annuelle
            ├── mean-RAs = nanmean(RAs)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-RA, mean-RAs
            ╷
            ├── ratio(mean-RAs, mean-RA)
            │   └─ Rapport solide/total
            │    ◦ Aucune agrégation temporelle
            ▼
           Rs_ratio

  ──────────────────────────────────────────────────────────────────────────
  v1.0   precipitation/snow/scalar/Rs_ratio.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c61fb586adb86c5def5392a1a37c45beeb19b9b2</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Rs_ratio"><code>Rs_ratio</code></a></dt><dd><span lang="en">Ratio of solid to total precipitation</span><span lang="fr">Rapport des précipitations solides aux précipitations totales</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/scalar/Rs_ratio.yaml) &middot; [back to the catalogue](../catalogue.md)
