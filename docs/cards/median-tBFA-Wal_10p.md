---
hide:
  - toc
---

# `median-tBFA-Wal_10p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tBFA-Wal_10p       Inter-annual median of the start of baseflow  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Median of the dates at which 10 % of the annual cumulative baseflow is
     reached

     phenomenon ─ baseflow
         season ─ annual
           form ─ scalar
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
            ╷
            ├── circular_median(tBFA-Wal_10p)
            │   │  periodicity=365.25
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-tBFA-Wal_10p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/median-tBFA-Wal_10p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:630c2beaf1f9eea10b124e14f1500baa51921e42</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-tBFA-Wal_10p    Médiane inter-annuelle du début des écoulements  │
  │                                                                   lents  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Médiane des dates à laquelle 10 % du cumul annuel du débit de base sont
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
            │      correspond à 10 % de la somme totale
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           tBFA-Wal_10p
            ╷
            ├── circular_median(tBFA-Wal_10p)
            │   │  periodicity=365.25
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-tBFA-Wal_10p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/baseflow/scalar/median-tBFA-Wal_10p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:630c2beaf1f9eea10b124e14f1500baa51921e42</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-tBFA-Wal_10p"><code>median-tBFA-Wal_10p</code></a></dt><dd><span lang="en">Inter-annual median of the start of baseflow</span><span lang="fr">Médiane inter-annuelle du début des écoulements lents</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/baseflow/scalar/median-tBFA-Wal_10p.yaml) &middot; [back to the catalogue](../catalogue.md)
