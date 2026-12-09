---
hide:
  - toc
---

# `Q30JNA-2`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q30JNA-2   Annual minimum of 30-day mean daily discharge with a return  │
  │                                                       period of 2 years  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 30-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q30J
            ╷
            ├── nanmin(Q30J)
            │   └─ Minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           Q30JNA
            ╷
            ├── return_level(Q30JNA)
            │   │  water_type=low
            │   └─ Calculation of the 2-year return period flow using the
            │      log-normal distribution
            │    ◦ No temporal aggregation
            ▼
           Q30JNA-2

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/Q30JNA-2.yaml
  https://archive.softwareheritage.org/swh:1:cnt:887eaaa56352bf01c2457c240e60a15aab9861d2</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Q30JNA-2            Minimum annuel de la moyenne sur 30 jours du débit  │
  │                                   journalier de période de retour 2 ans  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 30 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q30J
            ╷
            ├── nanmin(Q30J)
            │   └─ Minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           Q30JNA
            ╷
            ├── return_level(Q30JNA)
            │   │  water_type=low
            │   └─ Calcul du débit de période de retour 2 ans avec la loi
            │      log-normal
            │    ◦ Aucune agrégation temporelle
            ▼
           Q30JNA-2

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/Q30JNA-2.yaml
  https://archive.softwareheritage.org/swh:1:cnt:887eaaa56352bf01c2457c240e60a15aab9861d2</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Q30JNA-2"><code>Q30JNA-2</code></a></dt><dd><span lang="en">Annual minimum of 30-day mean daily discharge with a return period of 2 years</span><span lang="fr">Minimum annuel de la moyenne sur 30 jours du débit journalier de période de retour 2 ans</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/Q30JNA-2.yaml) &middot; [back to the catalogue](../catalogue.md)
