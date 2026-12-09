---
hide:
  - toc
---

# `dtxRA_ge1mm`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRA_ge1mm       Maximum number of consecutive rainy days in the year  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Maximum number of consecutive days in the year with at least 1 mm of
     precipitation

     phenomenon ─ wet days
         season ─ annual
           form ─ series
           unit ─ day
          input ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  longest episode, duration
            │   └─ Length of the longest period with precipitation of at least
            │      1 mm
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           dtxRA_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtxRA_ge1mm.yaml
  https://archive.softwareheritage.org/swh:1:cnt:97c15af7df269c153177013bcf78388078ef782a</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  dtxRA_ge1mm          Nombre maximal de jours pluvieux consécutifs dans  │
  │                                                                 l'année  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Nombre maximal de jours consécutifs dans l'année avec au moins 1 mm de
     précipitation

      phénomène ─ jours pluvieux
         saison ─ annuelle
          forme ─ série
          unité ─ jour
         entrée ─ RJ [mm]

            ╷
            ├── apply_threshold(RJ)
            │   │  plus long épisode, durée
            │   └─ Durée de la plus longue période avec des précipitations
            │      d'au moins 1 mm
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           dtxRA_ge1mm

  ──────────────────────────────────────────────────────────────────────────
  v2.0   precipitation/wet-days/series/dtxRA_ge1mm.yaml
  https://archive.softwareheritage.org/swh:1:cnt:97c15af7df269c153177013bcf78388078ef782a</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#dtxRA_ge1mm"><code>dtxRA_ge1mm</code></a></dt><dd><span lang="en">Maximum number of consecutive rainy days in the year</span><span lang="fr">Nombre maximal de jours pluvieux consécutifs dans l'année</span><span class="u">day</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/precipitation/wet-days/series/dtxRA_ge1mm.yaml) &middot; [back to the catalogue](../catalogue.md)
