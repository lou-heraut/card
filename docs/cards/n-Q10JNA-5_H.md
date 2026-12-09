---
hide:
  - toc
---

# `n-Q10JNA-5_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  n-Q10JNA-5_H      Number of years in the target horizon where VCN10 is  │
  │                    below or equal to VCN10-5 from the historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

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
            │   │  from date, ref_start, ref_end
            │   └─ Calculation of the 5-year return period flow with the
            │      log-normal distribution from the historical period
            │    ◦ A single value, repeated over the whole record
            ▼
           Q10JNA-5
            ╷
            ├── apply_threshold(Q10JNA)
            │   │  Q10JNA &lt;= Q10JNA-5, select=all, duration
            │   │  from date, horizon_start, horizon_end
            │   └─ Counting the number of Q10JNA in the target horizon below
            │      or equal to Q10JNA-5
            │    ◦ No temporal aggregation
            ▼
           n-Q10JNA-5

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/scalar/n-Q10JNA-5_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9c0cc03cacf61ff1037e329ef86a6ed06539dcbc</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  n-Q10JNA-5_H        Nombre d'années de l'horizon cible où le VCN10 est  │
  │                   inférieur ou égal au VCN10-5 de la période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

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
            │   │  d'après date, ref_start, ref_end
            │   └─ Calcul du débit de période de retour 5 ans avec la loi
            │      log-normal sur la période historique
            │    ◦ Une seule valeur, répétée sur toute la chronique
            ▼
           Q10JNA-5
            ╷
            ├── apply_threshold(Q10JNA)
            │   │  Q10JNA &lt;= Q10JNA-5, select=all, durée
            │   │  d'après date, horizon_start, horizon_end
            │   └─ Décompte du nombre de Q10JNA de l'horizon cible inférieurs
            │      ou égaux au Q10JNA-5
            │    ◦ Aucune agrégation temporelle
            ▼
           n-Q10JNA-5

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/scalar/n-Q10JNA-5_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9c0cc03cacf61ff1037e329ef86a6ed06539dcbc</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#n-Q10JNA-5"><code>n-Q10JNA-5</code></a></dt><dd><span lang="en">Number of years in the target horizon where VCN10 is below or equal to VCN10-5 from the historical period</span><span lang="fr">Nombre d'années de l'horizon cible où le VCN10 est inférieur ou égal au VCN10-5 de la période historique</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/n-Q10JNA-5_H.yaml) &middot; [back to the catalogue](../catalogue.md)
