---
hide:
  - toc
---

# `delta-vdxLF-Q10JNA_winter_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-vdxLF-Q10JNA_winter_H    Average change of the deficit volume of  │
  │                                     winter low flows between the target  │
  │                                           horizon and historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     In winter, sum of the differences between the 10-day mean and the maximum
     of VCN10, over the longest sequence below this threshold (November to
     April)

     phenomenon ─ low flows
         season ─ winter
           form ─ scalar
           unit ─ %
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
            ├── deficit_volume(Q10J)
            │   │  below max-Q10JNA_winter
            │   └─ Sum of the gaps between max-Q10JNA_winter and Q10J over the
            │      longest period below max-Q10JNA_winter
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           vdxLF-Q10JNA_winter
            ╷
            ├── delta(vdxLF-Q10JNA_winter, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-vdxLF-Q10JNA_winter

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v1.0   flow/low-flows/scalar/delta-vdxLF-Q10JNA_winter_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:45ba3fb92d3150e18714875f31b73e508795c3f4</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-vdxLF-Q10JNA_winter_H      Changement moyen du volume de déficit  │
  │                                        des basses eaux hivernales entre  │
  │                                l'horizon cible et la période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     En hiver, somme des écarts entre la moyenne sur 10 jours et le maximum
     des VCN10, sur la séquence la plus longue sous ce seuil (mois de novembre
     à avril)

      phénomène ─ basses eaux
         saison ─ hivernale
          forme ─ scalaire
          unité ─ %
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
            ├── deficit_volume(Q10J)
            │   │  sous max-Q10JNA_winter
            │   └─ Somme des écarts entre max-Q10JNA_winter et Q10J sur la
            │      plus longue période sous max-Q10JNA_winter
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           vdxLF-Q10JNA_winter
            ╷
            ├── delta(vdxLF-Q10JNA_winter, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-vdxLF-Q10JNA_winter

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v1.0   flow/low-flows/scalar/delta-vdxLF-Q10JNA_winter_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:45ba3fb92d3150e18714875f31b73e508795c3f4</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-vdxLF-Q10JNA_winter"><code>delta-vdxLF-Q10JNA_winter</code></a></dt><dd><span lang="en">Average change of the deficit volume of winter low flows between the target horizon and historical period</span><span lang="fr">Changement moyen du volume de déficit des basses eaux hivernales entre l'horizon cible et la période historique</span><span class="u">%</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/delta-vdxLF-Q10JNA_winter_H.yaml) &middot; [back to the catalogue](../catalogue.md)
