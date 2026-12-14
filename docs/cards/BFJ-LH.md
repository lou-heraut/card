---
hide:
  - toc
---

# `BFJ-LH`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  BFJ-LH                                    Base flow (Lyne and Hollick)  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Base flow separated from the hydrograph by the Lyne and Hollick recursive
     filter, in three passes with a parameter of 0.925

     phenomenon ─ baseflow
         season ─ record
           form ─ scalar
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── baseflow(QJ)
            │   │  method=LH
            │   └─ Extraction of the base flow (Lyne and Hollick)
            │    ◦ No temporal aggregation
            │    ◦ Cut beyond 10 missing years
            ▼
           BFJ-LH

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/baseflow/scalar/BFJ-LH.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c408cfb7f06777f673c0aff02cf7a4bd7106d646</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  BFJ-LH                                 Débit de base (Lyne et Hollick)  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit de base séparé de l'hydrogramme par le filtre récursif de Lyne et
     Hollick, en trois passes avec un paramètre de 0,925

      phénomène ─ débit de base
         saison ─ chronique
          forme ─ scalaire
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── baseflow(QJ)
            │   │  method=LH
            │   └─ Extraction du débit de base (Lyne et Hollick)
            │    ◦ Aucune agrégation temporelle
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           BFJ-LH

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/baseflow/scalar/BFJ-LH.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c408cfb7f06777f673c0aff02cf7a4bd7106d646</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#BFJ-LH"><code>BFJ-LH</code></a></dt><dd><span lang="en">Base flow (Lyne and Hollick)</span><span lang="fr">Débit de base (Lyne et Hollick)</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/BFJ-LH.yaml) &middot; [back to the catalogue](../catalogue.md)
