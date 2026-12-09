---
hide:
  - toc
---

# `median-dtBFA-Wal_10p90p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-dtBFA-Wal_10p90p         Inter-annual median of the duration of  │
  │                                                                baseflow  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Median of the durations between the start and end of baseflow

     phenomenon ─ baseflow
         season ─ annual
           form ─ scalar
           unit ─ day
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_duration(QJ)
            │   │  method=Wal
            │   └─ Number of days between the dates at which the baseflow
            │      (Wallingford) sum corresponds to 10 % and 90 % of the total
            │      baseflow sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           dtBFA-Wal_10p90p
            ╷
            ├── nanmedian(dtBFA-Wal_10p90p)
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-dtBFA-Wal_10p90p

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/baseflow/scalar/median-dtBFA-Wal_10p90p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4db713fee729ad689c1eab90c6f0ff85b99af359</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-dtBFA-Wal_10p90p         Médiane inter-annuelle de la durée des  │
  │                                                       écoulements lents  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Médiane des durées entre le début et la fin des écoulements lents

      phénomène ─ débit de base
         saison ─ annuelle
          forme ─ scalaire
          unité ─ jour
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_duration(QJ)
            │   │  method=Wal
            │   └─ Nombre de jours entre les dates auxquelles la somme du
            │      débit de base (Wallingford) correspond à 10 % et 90 % de la
            │      somme totale
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           dtBFA-Wal_10p90p
            ╷
            ├── nanmedian(dtBFA-Wal_10p90p)
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-dtBFA-Wal_10p90p

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/baseflow/scalar/median-dtBFA-Wal_10p90p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:4db713fee729ad689c1eab90c6f0ff85b99af359</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-dtBFA-Wal_10p90p"><code>median-dtBFA-Wal_10p90p</code></a></dt><dd><span lang="en">Inter-annual median of the duration of baseflow</span><span lang="fr">Médiane inter-annuelle de la durée des écoulements lents</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/median-dtBFA-Wal_10p90p.yaml) &middot; [back to the catalogue](../catalogue.md)
