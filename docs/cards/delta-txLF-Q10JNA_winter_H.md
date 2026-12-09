---
hide:
  - toc
---

# `delta-txLF-Q10JNA_winter_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-txLF-Q10JNA_winter_H      Average change of the center of winter  │
  │                                low flows between the target horizon and  │
  │                                                       historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     In winter, date of the minimal 10-day mean flow value below the threshold
     set at the maximum of VCN10 (November to April)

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
            ├── nanmin(Q10J)
            │   └─ Minimum of Q10J
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           Q10JNA_winter
            ╷
            ├── nanmax(Q10JNA_winter)
            │   └─ Maximum of Q10JNA_winter, taken as the threshold
            │    ◦ A single value, repeated over the whole record
            ▼
           max-Q10JNA_winter
            ╷
            ├── apply_threshold(Q10J)
            │   │  Q10J &lt;= max-Q10JNA_winter, longest episode, day of the
            │   │  minimum
            │   └─ Date of the minimum of Q10J over the longest period below
            │      max-Q10JNA_winter
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           txLF-Q10JNA_winter
            ╷
            ├── delta(txLF-Q10JNA_winter, date)
            │   │  relative=False
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-txLF-Q10JNA_winter

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v1.0   flow/low-flows/scalar/delta-txLF-Q10JNA_winter_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:b2ac72b2fb9422b9e45f5bc8df3ef0f0c158f5e9</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-txLF-Q10JNA_winter_H       Changement moyen du centre des basses  │
  │                                eaux hivernales entre l'horizon cible et  │
  │                                                   la période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     En hiver, date de la valeur minimale des débits moyens sur 10 jours sous
     le seuil fixé au maximum des VCN10 (mois de novembre à avril)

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
            ├── nanmin(Q10J)
            │   └─ Minimum de Q10J
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           Q10JNA_winter
            ╷
            ├── nanmax(Q10JNA_winter)
            │   └─ Maximum de Q10JNA_winter, pris comme seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            ▼
           max-Q10JNA_winter
            ╷
            ├── apply_threshold(Q10J)
            │   │  Q10J &lt;= max-Q10JNA_winter, plus long épisode, jour du
            │   │  minimum
            │   └─ Date du minimum de Q10J sur la plus longue période sous
            │      max-Q10JNA_winter
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           txLF-Q10JNA_winter
            ╷
            ├── delta(txLF-Q10JNA_winter, date)
            │   │  relative=False
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-txLF-Q10JNA_winter

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v1.0   flow/low-flows/scalar/delta-txLF-Q10JNA_winter_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:b2ac72b2fb9422b9e45f5bc8df3ef0f0c158f5e9</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-txLF-Q10JNA_winter"><code>delta-txLF-Q10JNA_winter</code></a></dt><dd><span lang="en">Average change of the center of winter low flows between the target horizon and historical period</span><span lang="fr">Changement moyen du centre des basses eaux hivernales entre l'horizon cible et la période historique</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/delta-txLF-Q10JNA_winter_H.yaml) &middot; [back to the catalogue](../catalogue.md)
