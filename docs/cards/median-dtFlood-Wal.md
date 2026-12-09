---
hide:
  - toc
---

# `median-dtFlood-Wal`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-dtFlood-Wal       Inter-annual median of the duration of floods  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Median of the durations of floods sampled by annual maxima

     phenomenon ─ high flows
         season ─ annual
           form ─ scalar
           unit ─ day
          input ─ QJ [m³·s⁻¹]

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
            ├── nanmedian(dtFlood-Wal)
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-dtFlood-Wal

  ──────────────────────────────────────────────────────────────────────────
  v4.0   flow/high-flows/scalar/median-dtFlood-Wal.yaml
  https://archive.softwareheritage.org/swh:1:cnt:e368f07a51a0203e1eb42ec006b0bb9b391e9976</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-dtFlood-Wal        Médiane inter-annuelle de la durée des crues  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Médiane des durées des crues échantillonnées par maxima annuel

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ jour
         entrée ─ QJ [m³·s⁻¹]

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
            ├── nanmedian(dtFlood-Wal)
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-dtFlood-Wal

  ──────────────────────────────────────────────────────────────────────────
  v4.0   flow/high-flows/scalar/median-dtFlood-Wal.yaml
  https://archive.softwareheritage.org/swh:1:cnt:e368f07a51a0203e1eb42ec006b0bb9b391e9976</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-dtFlood-Wal"><code>median-dtFlood-Wal</code></a></dt><dd><span lang="en">Inter-annual median of the duration of floods</span><span lang="fr">Médiane inter-annuelle de la durée des crues</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/scalar/median-dtFlood-Wal.yaml) &middot; [back to the catalogue](../catalogue.md)
