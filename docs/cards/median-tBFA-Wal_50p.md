---
hide:
  - toc
---

# `median-tBFA-Wal_50p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tBFA-Wal_50p      Inter-annual median of the center of baseflow  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Median of the dates at which 50 % of the annual cumulative baseflow is
     reached

     phenomenon ─ baseflow
         season ─ annual
           form ─ scalar
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── snowmelt_timing(QJ)
            │   │  method=Wal
            │   └─ Date at which the baseflow (Wallingford) sum Qb corresponds
            │      to 50 % of the total sum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           tBFA-Wal_50p
            ╷
            ├── circular_median(tBFA-Wal_50p)
            │   │  periodicity=365.25
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-tBFA-Wal_50p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/median-tBFA-Wal_50p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c6175063e7dd366e34cd879fd37855602c6835a2</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tBFA-Wal_50p   Médiane inter-annuelle du centre des écoulements  │
  │                                                                   lents  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Médiane des dates à laquelle 50 % du cumul annuel du débit de base sont
     atteints

      phénomène ─ débit de base
         saison ─ annuelle
          forme ─ scalaire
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
            ╷
            ├── circular_median(tBFA-Wal_50p)
            │   │  periodicity=365.25
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-tBFA-Wal_50p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/median-tBFA-Wal_50p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c6175063e7dd366e34cd879fd37855602c6835a2</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-tBFA-Wal_50p"><code>median-tBFA-Wal_50p</code></a></dt><dd><span lang="en">Inter-annual median of the center of baseflow</span><span lang="fr">Médiane inter-annuelle du centre des écoulements lents</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/median-tBFA-Wal_50p.yaml) &middot; [back to the catalogue](../catalogue.md)
