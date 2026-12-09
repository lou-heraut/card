---
hide:
  - toc
---

# `delta-fBF-LH_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-fBF-LH_H        Average change of the baseflow index between the  │
  │                          target horizon and historical period (Lyne and  │
  │                                                                Hollick)  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Ratio between mean inter-annual base flow and mean inter-annual flow, the
     base flow being separated from the hydrograph by the Lyne and Hollick
     recursive filter

     phenomenon ─ baseflow
         season ─ record
           form ─ scalar
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── baseflow(QJ)
            │   │  method=LH
            │   └─ Extraction of the base flow (Lyne and Hollick)
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           BFJ-LH
            ╷
            ├── delta(BFJ-LH, date)
            │   │  relative=False
            │   │  from ref_start, ref_end, horizon_start, horizon_end, QJ
            │   └─ Calculation of the BFI change between the historical period
            │      and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-fBF-LH

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/delta-fBF-LH_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d25108152654280e54b98a8518c17b32fdab0ebe</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-fBF-LH_H     Changement moyen de l'indice de débit de base entre  │
  │                       l'horizon cible et la période historique (Lyne et  │
  │                                                                Hollick)  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Rapport entre débit de base moyen inter-annuel et débit moyen
     inter-annuel, le débit de base étant séparé de l'hydrogramme par le
     filtre récursif de Lyne et Hollick

      phénomène ─ débit de base
         saison ─ chronique
          forme ─ scalaire
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── baseflow(QJ)
            │   │  method=LH
            │   └─ Extraction du débit de base (Lyne et Hollick)
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           BFJ-LH
            ╷
            ├── delta(BFJ-LH, date)
            │   │  relative=False
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end, QJ
            │   └─ Calcul du changement de BFI entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-fBF-LH

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/delta-fBF-LH_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d25108152654280e54b98a8518c17b32fdab0ebe</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-fBF-LH"><code>delta-fBF-LH</code></a></dt><dd><span lang="en">Average change of the baseflow index between the target horizon and historical period (Lyne and Hollick)</span><span lang="fr">Changement moyen de l'indice de débit de base entre l'horizon cible et la période historique (Lyne et Hollick)</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/delta-fBF-LH_H.yaml) &middot; [back to the catalogue](../catalogue.md)
