---
hide:
  - toc
---

# `median-tQ10JXA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tQ10JXA          Inter-annual median of the dates of the annual  │
  │                                            maximum of 10-day mean flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ high flows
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
            ├── nanargmax(Q10J)
            │   └─ Date of the maximum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           tQ10JXA
            ╷
            ├── circular_median(tQ10JXA)
            │   │  periodicity=365.25
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-tQ10JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/scalar/median-tQ10JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ffd0cc2cf26f6a1488ad7c241b3daf7e03d230fb</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tQ10JXA      Médiane inter-annuelle des dates du maximum annuel  │
  │                                          des débits moyens sur 10 jours  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ hautes eaux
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
            ├── nanargmax(Q10J)
            │   └─ Date du maximum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           tQ10JXA
            ╷
            ├── circular_median(tQ10JXA)
            │   │  periodicity=365.25
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-tQ10JXA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/scalar/median-tQ10JXA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ffd0cc2cf26f6a1488ad7c241b3daf7e03d230fb</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-tQ10JXA"><code>median-tQ10JXA</code></a></dt><dd><span lang="en">Inter-annual median of the dates of the annual maximum of 10-day mean flows</span><span lang="fr">Médiane inter-annuelle des dates du maximum annuel des débits moyens sur 10 jours</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/scalar/median-tQ10JXA.yaml) &middot; [back to the catalogue](../catalogue.md)
