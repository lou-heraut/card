---
hide:
  - toc
---

# `dtRA_ge50mm`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRA_ge50mm                    Number of extreme rain days in the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Number of days with at least 50 mm of precipitation

     phenomenon ─ heavy rain
         season ─ annual
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, duration
            │   └─ Number of days with precipitation of at least 50 mm
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           dtRA_ge50mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/dtRA_ge50mm.yaml
  https://archive.softwareheritage.org/swh:1:cnt:12feaa4af1c58880ea5a427d5b50cff0ea2896cd</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRA_ge50mm              Nombre de jours de pluie extrême dans l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Nombre de jours avec au moins 50 mm de précipitations

      phénomène ─ pluies fortes
         saison ─ annuelle
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, durée
            │   └─ Nombre de jours avec des précipitations d'au moins 50 mm
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           dtRA_ge50mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/heavy-rain/series/dtRA_ge50mm.yaml
  https://archive.softwareheritage.org/swh:1:cnt:12feaa4af1c58880ea5a427d5b50cff0ea2896cd</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtRA_ge50mm"><code>dtRA_ge50mm</code></a></dt><dd><span lang="en">Number of extreme rain days in the year</span><span lang="fr">Nombre de jours de pluie extrême dans l'année</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/heavy-rain/series/dtRA_ge50mm.yaml) &middot; [back to the catalogue](../catalogue.md)
