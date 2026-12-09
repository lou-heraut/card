---
hide:
  - toc
---

# `tQ10JNA_winter`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tQ10JNA_winter         Date of the winter minimum of 10-day mean flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Months from November to April

     phenomenon ─ low flows
         season ─ winter
           form ─ series
           unit ─ yearday
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            ▼
           Q10J
            ╷
            ├── nanargmin(Q10J)
            │   └─ Date of the minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           tQ10JNA_winter

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/tQ10JNA_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:982e053d3672a20e62b83e208d3aa7160b84407d</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  tQ10JNA_winter       Date du minimum hivernal des débits moyens sur 10  │
  │                                                                   jours  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Mois de novembre à avril

      phénomène ─ basses eaux
         saison ─ hivernale
          forme ─ série
          unité ─ jour de l'année
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            ▼
           Q10J
            ╷
            ├── nanargmin(Q10J)
            │   └─ Date du minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           tQ10JNA_winter

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/tQ10JNA_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:982e053d3672a20e62b83e208d3aa7160b84407d</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#tQ10JNA_winter"><code>tQ10JNA_winter</code></a></dt><dd><span lang="en">Date of the winter minimum of 10-day mean flows</span><span lang="fr">Date du minimum hivernal des débits moyens sur 10 jours</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/tQ10JNA_winter.yaml) &middot; [back to the catalogue](../catalogue.md)
