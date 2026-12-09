---
hide:
  - toc
---

# `delta-dtFlood-Wal_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-dtFlood-Wal_H   Average change of the duration of floods between  │
  │                                the target horizon and historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Duration of floods, sampled by annual maxima. The series exploited is the
     difference between the raw flow and the base flow, assimilated to runoff
     Qr. Floods are identified based on the annual maximum in the Qr series,
     and for each flood, the duration is defined as the number of days where
     Qr is above half of the annual maxima.

     phenomenon ─ high flows
         season ─ annual
           form ─ scalar
           unit ─ day
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── quickflow(QJ)
            │   └─ Difference between the daily flow and the base flow
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           QrJ-Wal
            ╷
            ├── nanmax(QrJ-Wal)
            │   └─ Maximum of QrJ-Wal
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           QrJXA-Wal
            ╷
            ├── ratio_longest_run(QrJXA-Wal, 2)
            │   └─ Division by two of QrJXA-Wal to obtain a threshold
            │    ◦ One value per year
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           lowLim
            ╷
            ├── apply_threshold(QrJ-Wal)
            │   │  QrJ-Wal &gt;= lowLim, select=QrJXA-Wal, duration
            │   └─ Number of days where QrJ-Wal is above lowLim
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           dtFlood-Wal
            ╷
            ├── delta(dtFlood-Wal, date)
            │   │  relative=False
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-dtFlood-Wal

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v5.0   flow/high-flows/scalar/delta-dtFlood-Wal_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ea42fe54870e21f2e2d8386cdfbd7a4059e34ac5</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-dtFlood-Wal_H       Changement moyen de la durée des crues entre  │
  │                                l'horizon cible et la période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Durée des crues, échantillonnées par maxima annuel. La série exploitée
     est la différence entre le débit brut et le débit de base, assimilé au
     ruissellement Qr. Les crues sont identifiées sur la base du maximum
     annuel dans la série des Qr et pour chaque crue, la durée est définie
     comme le nombre de jours où Qr est supérieur au maxima annuel divisé par
     2.

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ jour
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── quickflow(QJ)
            │   └─ Différence entre le débit journalier et le débit de base
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QrJ-Wal
            ╷
            ├── nanmax(QrJ-Wal)
            │   └─ Maximum de QrJ-Wal
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           QrJXA-Wal
            ╷
            ├── ratio_longest_run(QrJXA-Wal, 2)
            │   └─ Division par deux de QrJXA-Wal pour obtenir un seuil
            │    ◦ Une valeur par année
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           lowLim
            ╷
            ├── apply_threshold(QrJ-Wal)
            │   │  QrJ-Wal &gt;= lowLim, select=QrJXA-Wal, durée
            │   └─ Nombre de jours où QrJ-Wal dépasse lowLim
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           dtFlood-Wal
            ╷
            ├── delta(dtFlood-Wal, date)
            │   │  relative=False
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-dtFlood-Wal

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v5.0   flow/high-flows/scalar/delta-dtFlood-Wal_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:ea42fe54870e21f2e2d8386cdfbd7a4059e34ac5</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-dtFlood-Wal"><code>delta-dtFlood-Wal</code></a></dt><dd><span lang="en">Average change of the duration of floods between the target horizon and historical period</span><span lang="fr">Changement moyen de la durée des crues entre l'horizon cible et la période historique</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/scalar/delta-dtFlood-Wal_H.yaml) &middot; [back to the catalogue](../catalogue.md)
