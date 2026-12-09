---
hide:
  - toc
---

# `startxLF-Q10JNA_winter`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  startxLF-Q10JNA_winter                       Start of winter low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     In winter, date of the first 10-day mean flow value below the threshold
     set at the maximum of VCN10 (November to April)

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
            ├── nanmin(Q10J)
            │   └─ Minimum of Q10J
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           Q10JNA_winter
            ╷
            ├── nanmax(Q10JNA_winter)
            │   └─ Maximum of Q10JNA_winter, taken as the threshold
            │    ◦ A single value, repeated over the whole record
            ▼
           max-Q10JNA_winter
            ╷
            ├── apply_threshold(Q10J)
            │   │  Q10J &lt;= max-Q10JNA_winter, longest episode, first day
            │   └─ Date of the first day of the longest period below
            │      max-Q10JNA_winter
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           startxLF-Q10JNA_winter

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/startxLF-Q10JNA_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:3dc6737af237d7cadba380fc51d8832192ad8174</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  startxLF-Q10JNA_winter                Début des basses eaux hivernales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     En hiver, date de la première valeur de débits moyens sur 10 jours sous
     le seuil fixé au maximum des VCN10 (mois de novembre à avril)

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
            ├── nanmin(Q10J)
            │   └─ Minimum de Q10J
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           Q10JNA_winter
            ╷
            ├── nanmax(Q10JNA_winter)
            │   └─ Maximum de Q10JNA_winter, pris comme seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            ▼
           max-Q10JNA_winter
            ╷
            ├── apply_threshold(Q10J)
            │   │  Q10J &lt;= max-Q10JNA_winter, plus long épisode, premier jour
            │   └─ Date du premier jour de la plus longue période sous
            │      max-Q10JNA_winter
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           startxLF-Q10JNA_winter

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/startxLF-Q10JNA_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:3dc6737af237d7cadba380fc51d8832192ad8174</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#startxLF-Q10JNA_winter"><code>startxLF-Q10JNA_winter</code></a></dt><dd><span lang="en">Start of winter low flows</span><span lang="fr">Début des basses eaux hivernales</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/startxLF-Q10JNA_winter.yaml) &middot; [back to the catalogue](../catalogue.md)
