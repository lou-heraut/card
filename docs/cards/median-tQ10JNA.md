---
hide:
  - toc
---

# `median-tQ10JNA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tQ10JNA          Inter-annual median of the dates of the annual  │
  │                                            minimum of 10-day mean flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q10J
            ╷
            ├── nanargmin(Q10J)
            │   └─ Date of the minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           tQ10JNA
            ╷
            ├── circular_median(tQ10JNA)
            │   │  periodicity=365.25
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-tQ10JNA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/median-tQ10JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:570d5d6f1d132be7fec26fac369db4782a0b93d3</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tQ10JNA      Médiane inter-annuelle des dates du minimum annuel  │
  │                                          des débits moyens sur 10 jours  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ jour de l'année
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q10J
            ╷
            ├── nanargmin(Q10J)
            │   └─ Date du minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           tQ10JNA
            ╷
            ├── circular_median(tQ10JNA)
            │   │  periodicity=365.25
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-tQ10JNA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/median-tQ10JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:570d5d6f1d132be7fec26fac369db4782a0b93d3</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-tQ10JNA"><code>median-tQ10JNA</code></a></dt><dd><span lang="en">Inter-annual median of the dates of the annual minimum of 10-day mean flows</span><span lang="fr">Médiane inter-annuelle des dates du minimum annuel des débits moyens sur 10 jours</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/median-tQ10JNA.yaml) &middot; [back to the catalogue](../catalogue.md)
