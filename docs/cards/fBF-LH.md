---
hide:
  - toc
---

# `fBF-LH`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fBF-LH                               Baseflow index (Lyne and Hollick)  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Ratio between mean inter-annual base flow and mean inter-annual flow, the
     base flow being separated from the hydrograph by the Lyne and Hollick
     recursive filter

     phenomenon ─ baseflow
         season ─ record
           form ─ scalar
           unit ─ without unit
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── baseflow(QJ)
            │   │  method=LH
            │   └─ Extraction of the base flow (Lyne and Hollick)
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           BFJ-LH
            ╷
            ├── BFI(QJ, BFJ-LH)
            │   └─ Calculation of the Base Flow Index (BFI)
            │    ◦ No temporal aggregation
            ▼
           fBF-LH

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/fBF-LH.yaml
  https://archive.softwareheritage.org/swh:1:cnt:23dca77b385649e1051545cafa171c9996dd53c2</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fBF-LH                       Indice de débit de base (Lyne et Hollick)  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Rapport entre débit de base moyen inter-annuel et débit moyen
     inter-annuel, le débit de base étant séparé de l'hydrogramme par le
     filtre récursif de Lyne et Hollick

      phénomène ─ débit de base
         saison ─ chronique
          forme ─ scalaire
          unité ─ sans unité
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── baseflow(QJ)
            │   │  method=LH
            │   └─ Extraction du débit de base (Lyne et Hollick)
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           BFJ-LH
            ╷
            ├── BFI(QJ, BFJ-LH)
            │   └─ Calcul du BFI
            │    ◦ Aucune agrégation temporelle
            ▼
           fBF-LH

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/fBF-LH.yaml
  https://archive.softwareheritage.org/swh:1:cnt:23dca77b385649e1051545cafa171c9996dd53c2</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#fBF-LH"><code>fBF-LH</code></a></dt><dd><span lang="en">Baseflow index (Lyne and Hollick)</span><span lang="fr">Indice de débit de base (Lyne et Hollick)</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/fBF-LH.yaml) &middot; [back to the catalogue](../catalogue.md)
