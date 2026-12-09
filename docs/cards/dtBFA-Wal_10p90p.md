---
hide:
  - toc
---

# `dtBFA-Wal_10p90p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtBFA-Wal_10p90p                                 Duration of low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Duration between the start and end of low flows

     phenomenon ─ baseflow
         season ─ annual
           form ─ series
           unit ─ day
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_duration(QJ)
            │   │  method=Wal
            │   └─ Number of days between the dates when the baseflow
            │      (Wallingford) sum corresponds to 10 % and 90 % of the total
            │      sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           dtBFA-Wal_10p90p

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/baseflow/series/dtBFA-Wal_10p90p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c2676a4d7a31afb00c31c3d054597ae6f9459f14</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtBFA-Wal_10p90p                           Durée des écoulements lents  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Durée entre le début et la fin des écoulements lents

      phénomène ─ débit de base
         saison ─ annuelle
          forme ─ série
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

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/baseflow/series/dtBFA-Wal_10p90p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c2676a4d7a31afb00c31c3d054597ae6f9459f14</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtBFA-Wal_10p90p"><code>dtBFA-Wal_10p90p</code></a></dt><dd><span lang="en">Duration of low flows</span><span lang="fr">Durée des écoulements lents</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/series/dtBFA-Wal_10p90p.yaml) &middot; [back to the catalogue](../catalogue.md)
