---
hide:
  - toc
---

# `vLF_winter`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  vLF_winter                          Deficit volume of winter low flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     In winter, sum of the differences between the 10-day mean and the maximum
     of VCN10, over the longest sequence below this threshold (November to
     April)

     phenomenon ─ low flows
         season ─ winter
           form ─ series
           unit ─ hm³
          input ─ Q [m³·s⁻¹]

            ╷
            ├── rollmean_center(Q)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            ▼
           VC10
            ╷
            ├── nanmin(VC10)
            │   └─ Minimum of VC10
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           VCN10_winter
            ╷
            ├── nanmax(VCN10_winter)
            │   └─ Maximum of VCN10_winter, taken as the threshold
            │    ◦ A single value, repeated over the whole record
            ▼
           upLim
            ╷
            ├── deficit_volume(VC10)
            │   │  below upLim
            │   └─ Sum of the gaps between upLim and VC10 over the longest
            │      period below upLim
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Partial window, from 11-01 to 04-30
            ▼
           vLF_winter

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/vLF_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c49ba5114ff6569e22a48bb70a46dc3c48638ff9</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  vLF_winter                Volume de déficit des basses eaux hivernales  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     En hiver, somme des écarts entre la moyenne sur 10 jours et le maximum
     des VCN10, sur la séquence la plus longue sous ce seuil (mois de novembre
     à avril)

      phénomène ─ basses eaux
         saison ─ hivernale
          forme ─ série
          unité ─ hm³
         entrée ─ Q [m³·s⁻¹]

            ╷
            ├── rollmean_center(Q)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            ▼
           VC10
            ╷
            ├── nanmin(VC10)
            │   └─ Minimum de VC10
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           VCN10_winter
            ╷
            ├── nanmax(VCN10_winter)
            │   └─ Maximum de VCN10_winter, pris comme seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            ▼
           upLim
            ╷
            ├── deficit_volume(VC10)
            │   │  sous upLim
            │   └─ Somme des écarts entre upLim et VC10 sur la plus longue
            │      période sous upLim
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓··················┃┃··················▓▓▓▓▓▓
            │      Fenêtre partielle, du 01-11 au 30-04
            ▼
           vLF_winter

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/series/vLF_winter.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c49ba5114ff6569e22a48bb70a46dc3c48638ff9</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#vLF_winter"><code>vLF_winter</code></a></dt><dd><span lang="en">Deficit volume of winter low flows</span><span lang="fr">Volume de déficit des basses eaux hivernales</span><span class="u">hm³</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/series/vLF_winter.yaml) &middot; [back to the catalogue](../catalogue.md)
