---
hide:
  - toc
---

# `QJNA_winter`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QJNA_winter                          Winter minimum of daily discharge  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ low flows
         season ─ winter
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmin(QJ)
            │   └─ Minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           QJNA_winter

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/series/QJNA_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d640c0e3e5635aaa6e54b4540f50c40a4fcc1267</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QJNA_winter                       Minimum hivernal du débit journalier  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ basses eaux
         saison ─ hivernale
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmin(QJ)
            │   └─ Minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           QJNA_winter

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/series/QJNA_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:d640c0e3e5635aaa6e54b4540f50c40a4fcc1267</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#QJNA_winter"><code>QJNA_winter</code></a></dt><dd><span lang="en">Winter minimum of daily discharge</span><span lang="fr">Minimum hivernal du débit journalier</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/QJNA_winter.yaml) &middot; [back to the catalogue](../catalogue.md)
