---
hide:
  - toc
---

# `delta-tQ10JNA_winter_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-tQ10JNA_winter_H        Average change of the date of the winter  │
  │                                minimum of 10-day mean flows between the  │
  │                                    target horizon and historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Months from November to April

     phenomenon ─ low flows
         season ─ winter
           form ─ scalar
           unit ─ day
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── rollmean_center(QJ)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            ▼
           Q10J
            ╷
            ├── nanargmin(Q10J)
            │   └─ Date of the minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           tQ10JNA_winter
            ╷
            ├── delta(tQ10JNA_winter, date)
            │   │  relative=False
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-tQ10JNA_winter

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/delta-tQ10JNA_winter_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:7dbf83eb01aea2197cdd1ea02ffbda60d8fcc189</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-tQ10JNA_winter_H          Changement moyen de la date du minimum  │
  │                           hivernal des débits moyens sur 10 jours entre  │
  │                                l'horizon cible et la période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Mois de novembre à avril

      phénomène ─ basses eaux
         saison ─ hivernale
          forme ─ scalaire
          unité ─ jour
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            ▼
           Q10J
            ╷
            ├── nanargmin(Q10J)
            │   └─ Date du minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           tQ10JNA_winter
            ╷
            ├── delta(tQ10JNA_winter, date)
            │   │  relative=False
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-tQ10JNA_winter

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/delta-tQ10JNA_winter_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:7dbf83eb01aea2197cdd1ea02ffbda60d8fcc189</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-tQ10JNA_winter"><code>delta-tQ10JNA_winter</code></a></dt><dd><span lang="en">Average change of the date of the winter minimum of 10-day mean flows between the target horizon and historical period</span><span lang="fr">Changement moyen de la date du minimum hivernal des débits moyens sur 10 jours entre l'horizon cible et la période historique</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/delta-tQ10JNA_winter_H.yaml) &middot; [back to the catalogue](../catalogue.md)
