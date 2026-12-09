---
hide:
  - toc
---

# `BFmag-Wal`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  BFmag-Wal                                           Baseflow magnitude  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Relative amplitude of the inter-annual daily regime of base flow: the gap
     between its maximum and its minimum, divided by the maximum. It ranges
     from 0, for a base flow that stays the same all year, to 1, for a base
     flow that falls to zero in the dry season. Horner (2020) introduced it as
     a signature of how much slow flow varies between the wet and the dry
     season, computed on base flow separated by the Wallingford method
     (Gustard et al., 1992). In his sensitivity analysis of a distributed
     hydrological model, a higher value is linked almost only to a faster
     depletion of groundwater. The TOSSH toolbox computes a signature of the
     same name as the raw gap between maximum and minimum, in mm, without
     dividing by the maximum.

     phenomenon ─ baseflow
         season ─ record
           form ─ scalar
           unit ─ without unit
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── baseflow(QJ)
            │   │  method=Wal
            │   └─ Extraction of the base flow (Wallingford)
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           BFJ-Wal
            ╷
            ├── nanmean(BFJ-Wal)
            │   └─ Average of the base flow mean-BFJ-Wal_yearday
            │    ◦ One value per day of year
            │    ◦ At most 3 % missing
            ▼
           mean-BFJ-Wal_yearday
            ╷
            ├── BFM(mean-BFJ-Wal_yearday)
            │   └─ Calculation of the base flow magnitude BFmag-Wal
            │    ◦ No temporal aggregation
            ▼
           BFmag-Wal

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/BFmag-Wal.yaml
  https://archive.softwareheritage.org/swh:1:cnt:fb6b9318192de600b966081f36cbcc4f48dcadea</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  BFmag-Wal                                   Magnitude du débit de base  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Amplitude relative du régime journalier inter-annuel du débit de base :
     écart entre son maximum et son minimum, rapporté au maximum. Elle va de
     0, pour un débit de base constant dans l'année, à 1, pour un débit de
     base qui s'annule en saison sèche. Horner (2020) l'a introduite comme
     signature de la variation des écoulements lents entre saison humide et
     saison sèche, calculée sur le débit de base séparé par la méthode de
     Wallingford (Gustard et al., 1992). Dans son analyse de sensibilité d'un
     modèle hydrologique distribué, une valeur plus forte est liée presque
     seulement à une vidange plus rapide des eaux souterraines. La boîte à
     outils TOSSH calcule une signature de même nom comme l'écart brut entre
     maximum et minimum, en mm, sans le rapporter au maximum.

      phénomène ─ débit de base
         saison ─ chronique
          forme ─ scalaire
          unité ─ sans unité
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── baseflow(QJ)
            │   │  method=Wal
            │   └─ Extraction du débit de base (Wallingford)
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           BFJ-Wal
            ╷
            ├── nanmean(BFJ-Wal)
            │   └─ Moyenne du débit de base mean-BFJ-Wal_yearday
            │    ◦ Une valeur par jour de l'année
            │    ◦ Au plus 3 % de lacunes
            ▼
           mean-BFJ-Wal_yearday
            ╷
            ├── BFM(mean-BFJ-Wal_yearday)
            │   └─ Calcul du BFmag-Wal
            │    ◦ Aucune agrégation temporelle
            ▼
           BFmag-Wal

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/BFmag-Wal.yaml
  https://archive.softwareheritage.org/swh:1:cnt:fb6b9318192de600b966081f36cbcc4f48dcadea</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#BFmag-Wal"><code>BFmag-Wal</code></a></dt><dd><span lang="en">Baseflow magnitude</span><span lang="fr">Magnitude du débit de base</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/BFmag-Wal.yaml) &middot; [back to the catalogue](../catalogue.md)
