---
hide:
  - toc
---

# `tBFA-Wal_10p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tBFA-Wal_10p                                        Start of low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Date when 10 % of the annual cumulative baseflow is reached

     phenomenon ─ baseflow
         season ─ annual
           form ─ series
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_timing(QJ)
            │   │  method=Wal
            │   └─ Date when the baseflow (Wallingford) sum corresponds to 10
            │      % of the total sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           tBFA-Wal_10p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/series/tBFA-Wal_10p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c967dad3d7991bf282707ab5e931be7f520bd049</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tBFA-Wal_10p                               Début des écoulements lents  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Date à laquelle 10 % du cumul annuel du débit de base sont atteints

      phénomène ─ débit de base
         saison ─ annuelle
          forme ─ série
          unité ─ jour de l'année
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_timing(QJ)
            │   │  method=Wal
            │   └─ Date à laquelle la somme du débit de base (Wallingford)
            │      correspond à 10 % de la somme totale
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           tBFA-Wal_10p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/series/tBFA-Wal_10p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c967dad3d7991bf282707ab5e931be7f520bd049</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#tBFA-Wal_10p"><code>tBFA-Wal_10p</code></a></dt><dd><span lang="en">Start of low flows</span><span lang="fr">Début des écoulements lents</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/series/tBFA-Wal_10p.yaml) &middot; [back to the catalogue](../catalogue.md)
