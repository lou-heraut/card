---
hide:
  - toc
---

# `fRl`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRl                             Ratio of liquid to total precipitation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ snow
         season ─ annual
           form ─ scalar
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
            ├── mean-RA = nanmean(RA)
            │   └─ Inter-annual mean
            ├── mean-RlA = nanmean(RlA)
            │   └─ Inter-annual mean
            │    ◦ No temporal aggregation
            ▼
           mean-RA, mean-RlA
            ╷
            ├── ratio(mean-RlA, mean-RA)
            │   └─ Liquid/total ratio
            │    ◦ No temporal aggregation
            ▼
           fRl

  ──────────────────────────────────────────────────────────────────────────
  v1.0   precipitation/snow/scalar/fRl.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6f3b6f00c39779c7fd58857f1850bbdb7336f457</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fRl     Rapport des précipitations liquides aux précipitations totales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ neige
         saison ─ annuelle
          forme ─ scalaire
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
            ├── mean-RA = nanmean(RA)
            │   └─ Moyenne inter-annuelle
            ├── mean-RlA = nanmean(RlA)
            │   └─ Moyenne inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           mean-RA, mean-RlA
            ╷
            ├── ratio(mean-RlA, mean-RA)
            │   └─ Rapport liquide/total
            │    ◦ Aucune agrégation temporelle
            ▼
           fRl

  ──────────────────────────────────────────────────────────────────────────
  v1.0   precipitation/snow/scalar/fRl.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6f3b6f00c39779c7fd58857f1850bbdb7336f457</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#fRl"><code>fRl</code></a></dt><dd><span lang="en">Ratio of liquid to total precipitation</span><span lang="fr">Rapport des précipitations liquides aux précipitations totales</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/snow/scalar/fRl.yaml) &middot; [back to the catalogue](../catalogue.md)
