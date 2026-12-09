---
hide:
  - toc
---

# `tBFA-Wal_50p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tBFA-Wal_50p                                       Center of low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Date when 50 % of the annual cumulative baseflow is reached

     phenomenon ─ baseflow
         season ─ annual
           form ─ series
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_timing(QJ)
            │   │  method=Wal
            │   └─ Date when the baseflow (Wallingford) sum corresponds to 50
            │      % of the total sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           tBFA-Wal_50p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/series/tBFA-Wal_50p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:99d5f64db809005dcd0e3454e118b539b089c6b5</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tBFA-Wal_50p                              Centre des écoulements lents  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Date à laquelle 50 % du cumul annuel du débit de base sont atteints

      phénomène ─ débit de base
         saison ─ annuelle
          forme ─ série
          unité ─ jour de l'année
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_timing(QJ)
            │   │  method=Wal
            │   └─ Date à laquelle la somme du débit de base (Wallingford)
            │      correspond à 50 % de la somme totale
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           tBFA-Wal_50p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/series/tBFA-Wal_50p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:99d5f64db809005dcd0e3454e118b539b089c6b5</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#tBFA-Wal_50p"><code>tBFA-Wal_50p</code></a></dt><dd><span lang="en">Center of low flows</span><span lang="fr">Centre des écoulements lents</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/series/tBFA-Wal_50p.yaml) &middot; [back to the catalogue](../catalogue.md)
