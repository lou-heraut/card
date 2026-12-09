---
hide:
  - toc
---

# `Q10JNA-5`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q10JNA-5   Annual minimum of 10-day mean daily discharge with a return  │
  │                                                       period of 5 years  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q10J
            ╷
            ├── nanmin(Q10J)
            │   └─ Minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           Q10JNA
            ╷
            ├── return_level(Q10JNA)
            │   │  water_type=low
            │   └─ Calculation of the 5-year return period flow with the
            │      log-normal distribution
            │    ◦ No temporal aggregation
            ▼
           Q10JNA-5

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/Q10JNA-5.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ef8a92a60573310752bc9d707d103f38746c6f10</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q10JNA-5            Minimum annuel de la moyenne sur 10 jours du débit  │
  │                             journalier VCN10 de période de retour 5 ans  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q10J
            ╷
            ├── nanmin(Q10J)
            │   └─ Minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           Q10JNA
            ╷
            ├── return_level(Q10JNA)
            │   │  water_type=low
            │   └─ Calcul du débit de période de retour 5 ans avec la loi
            │      log-normale
            │    ◦ Aucune agrégation temporelle
            ▼
           Q10JNA-5

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/Q10JNA-5.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ef8a92a60573310752bc9d707d103f38746c6f10</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q10JNA-5"><code>Q10JNA-5</code></a></dt><dd><span lang="en">Annual minimum of 10-day mean daily discharge with a return period of 5 years</span><span lang="fr">Minimum annuel de la moyenne sur 10 jours du débit journalier VCN10 de période de retour 5 ans</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/Q10JNA-5.yaml) &middot; [back to the catalogue](../catalogue.md)
