---
hide:
  - toc
---

# `rp-Q30JNA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  rp-Q30JNA          Return period of the station's regulatory threshold  │
  │                   discharge in the distribution of the annual minima of  │
  │                                                       30-day mean flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Inverse of the return-level fiches (VCN30-2) - the log-normal law is
     fitted on the VCN30 series and evaluated at the constant threshold
     discharge Q_lim given by regulatory texts (e.g. DOE, DCR); a threshold
     far below the fitted law gives an extrapolated return period, reported as
     is

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
           unit ─ year
         inputs ─ QJ [m³·s⁻¹], Q_lim [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 30-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q30J
            ╷
            ├── Q30JNA = nanmin(Q30J)
            │   └─ Minimum of Q30J
            ├── Qlim = nanmean(Q_lim)
            │   └─ Mean of the Q_lim threshold
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           Q30JNA, Qlim
            ╷
            ├── return_period(Q30JNA)
            │   │  below Qlim, water_type=low
            │   └─ Return period of the Q_lim threshold with the log-normal
            │      distribution
            │    ◦ No temporal aggregation
            ▼
           rp-Q30JNA

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/scalar/rp-Q30JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:acc18d051f5198d5e0fce25afa321812c1a18dfa</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  rp-Q30JNA         Période de retour du débit seuil réglementaire de la  │
  │                   station dans la distribution des minimums annuels des  │
  │                                              débits moyens sur 30 jours  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Inverse des fiches de niveau de retour (VCN30-2) - la loi log-normale est
     ajustée sur la série des VCN30 puis évaluée au débit seuil constant Q_lim
     donné par les textes réglementaires (par exemple DOE, DCR) ; un seuil
     loin du corps de la loi donne une période de retour extrapolée, restituée
     telle quelle

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ an
        entrées ─ QJ [m³·s⁻¹], Q_lim [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 30 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q30J
            ╷
            ├── Q30JNA = nanmin(Q30J)
            │   └─ Minimum de Q30J
            ├── Qlim = nanmean(Q_lim)
            │   └─ Moyenne du seuil Q_lim
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           Q30JNA, Qlim
            ╷
            ├── return_period(Q30JNA)
            │   │  sous Qlim, water_type=low
            │   └─ Période de retour du seuil Q_lim avec la loi log-normale
            │    ◦ Aucune agrégation temporelle
            ▼
           rp-Q30JNA

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/scalar/rp-Q30JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:acc18d051f5198d5e0fce25afa321812c1a18dfa</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#rp-Q30JNA"><code>rp-Q30JNA</code></a></dt><dd><span lang="en">Return period of the station's regulatory threshold discharge in the distribution of the annual minima of 30-day mean flows</span><span lang="fr">Période de retour du débit seuil réglementaire de la station dans la distribution des minimums annuels des débits moyens sur 30 jours</span><span class="u">year</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/rp-Q30JNA.yaml) &middot; [back to the catalogue](../catalogue.md)
