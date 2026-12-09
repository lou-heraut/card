---
hide:
  - toc
---

# `txLF-Q10JNA_summer`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  txLF-Q10JNA_summer                          Center of summer low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     In summer, date of the minimal 10-day mean flow value below the threshold
     set at the maximum of VCN10 (May to November)

     phenomenon ─ low flows
         season ─ summer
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
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Partial window, from 05-01 to 11-30
            ▼
           Q10JNA_summer
            ╷
            ├── nanmax(Q10JNA_summer)
            │   └─ Maximum of Q10JNA_summer, taken as the threshold
            │    ◦ A single value, repeated over the whole record
            ▼
           max-Q10JNA_summer
            ╷
            ├── apply_threshold(Q10J)
            │   │  Q10J &lt;= max-Q10JNA_summer, longest episode, day of the
            │   │  minimum
            │   └─ Date of the minimum of Q10J over the longest period below
            │      max-Q10JNA_summer
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Partial window, from 05-01 to 11-30
            ▼
           txLF-Q10JNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/txLF-Q10JNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6a11b29a9083fe22e69b8586b8e5dcba3eaea771</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  txLF-Q10JNA_summer                    Centre des basses eaux estivales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     En été, date de la valeur minimale des débits moyens sur 10 jours sous le
     seuil fixé au maximum des VCN10 (mois de mai à novembre)

      phénomène ─ basses eaux
         saison ─ estivale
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
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Fenêtre partielle, du 01-05 au 30-11
            ▼
           Q10JNA_summer
            ╷
            ├── nanmax(Q10JNA_summer)
            │   └─ Maximum de Q10JNA_summer, pris comme seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            ▼
           max-Q10JNA_summer
            ╷
            ├── apply_threshold(Q10J)
            │   │  Q10J &lt;= max-Q10JNA_summer, plus long épisode, jour du
            │   │  minimum
            │   └─ Date du minimum de Q10J sur la plus longue période sous
            │      max-Q10JNA_summer
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Fenêtre partielle, du 01-05 au 30-11
            ▼
           txLF-Q10JNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/txLF-Q10JNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6a11b29a9083fe22e69b8586b8e5dcba3eaea771</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#txLF-Q10JNA_summer"><code>txLF-Q10JNA_summer</code></a></dt><dd><span lang="en">Center of summer low flows</span><span lang="fr">Centre des basses eaux estivales</span><span class="u">yearday</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/txLF-Q10JNA_summer.yaml) &middot; [back to the catalogue](../catalogue.md)
