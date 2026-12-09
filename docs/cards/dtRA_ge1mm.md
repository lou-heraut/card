---
hide:
  - toc
---

# `dtRA_ge1mm`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRA_ge1mm                            Number of rainy days in the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Number of days with at least 1 mm of precipitation

     phenomenon ─ wet days
         season ─ annual
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, duration
            │   └─ Number of days with precipitation of at least 1 mm
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           dtRA_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtRA_ge1mm.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9433d75c5e9e977c67dcfd1f6b9b920dca53ff5f</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtRA_ge1mm                       Nombre de jours pluvieux dans l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Nombre de jours avec au moins 1 mm de précipitations

      phénomène ─ jours pluvieux
         saison ─ annuelle
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  select=all, durée
            │   └─ Nombre de jours avec des précipitations d'au moins 1 mm
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           dtRA_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtRA_ge1mm.yaml
  https://archive.softwareheritage.org/swh:1:cnt:9433d75c5e9e977c67dcfd1f6b9b920dca53ff5f</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtRA_ge1mm"><code>dtRA_ge1mm</code></a></dt><dd><span lang="en">Number of rainy days in the year</span><span lang="fr">Nombre de jours pluvieux dans l'année</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/wet-days/series/dtRA_ge1mm.yaml) &middot; [back to the catalogue](../catalogue.md)
