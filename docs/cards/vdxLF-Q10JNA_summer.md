---
hide:
  - toc
---

# `vdxLF-Q10JNA_summer`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  vdxLF-Q10JNA_summer                 Deficit volume of summer low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     In summer, sum of the differences between the 10-day mean and the maximum
     of VCN10, over the longest sequence below this threshold (May to
     November)

     phenomenon ─ low flows
         season ─ summer
           form ─ series
           unit ─ hm³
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
            ├── deficit_volume(Q10J)
            │   │  below max-Q10JNA_summer
            │   └─ Sum of the gaps between max-Q10JNA_summer and Q10J over the
            │      longest period below max-Q10JNA_summer
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Partial window, from 05-01 to 11-30
            ▼
           vdxLF-Q10JNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/vdxLF-Q10JNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:81efa41107edfbea564ed6eafb1bbd020325f779</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  vdxLF-Q10JNA_summer        Volume de déficit des basses eaux estivales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     En été, somme des écarts entre la moyenne sur 10 jours et le maximum des
     VCN10, sur la séquence la plus longue sous ce seuil (mois de mai à
     novembre)

      phénomène ─ basses eaux
         saison ─ estivale
          forme ─ série
          unité ─ hm³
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
            ├── deficit_volume(Q10J)
            │   │  sous max-Q10JNA_summer
            │   └─ Somme des écarts entre max-Q10JNA_summer et Q10J sur la
            │      plus longue période sous max-Q10JNA_summer
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ············┃▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃···
            │      Fenêtre partielle, du 01-05 au 30-11
            ▼
           vdxLF-Q10JNA_summer

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/vdxLF-Q10JNA_summer.yaml
  https://archive.softwareheritage.org/swh:1:cnt:81efa41107edfbea564ed6eafb1bbd020325f779</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#vdxLF-Q10JNA_summer"><code>vdxLF-Q10JNA_summer</code></a></dt><dd><span lang="en">Deficit volume of summer low flows</span><span lang="fr">Volume de déficit des basses eaux estivales</span><span class="u">hm³</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/vdxLF-Q10JNA_summer.yaml) &middot; [back to the catalogue](../catalogue.md)
