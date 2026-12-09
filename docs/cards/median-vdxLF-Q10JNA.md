---
hide:
  - toc
---

# `median-vdxLF-Q10JNA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-vdxLF-Q10JNA   Inter-annual median of the deficit volume of low  │
  │                                                                   flows  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Median of the sums of the differences between the 10-day mean and the
     maximum of VCN10, over the longest sequence below this threshold

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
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
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           Q10JNA
            ╷
            ├── nanmax(Q10JNA)
            │   └─ Maximum of Q10JNA, taken as the threshold
            │    ◦ A single value, repeated over the whole record
            ▼
           max-Q10JNA
            ╷
            ├── deficit_volume(Q10J)
            │   │  below max-Q10JNA
            │   └─ Sum of the gaps between max-Q10JNA and Q10J over the
            │      longest period below max-Q10JNA
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           vdxLF-Q10JNA
            ╷
            ├── nanmedian(vdxLF-Q10JNA)
            │   └─ Inter-annual median
            │    ◦ No temporal aggregation
            ▼
           median-vdxLF-Q10JNA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/median-vdxLF-Q10JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:40086cdfe6782babaa4ca85b295b50344c8847c0</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-vdxLF-Q10JNA      Médiane inter-annuelle des volumes de déficit  │
  │                                                         des basses eaux  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Médiane des sommes des écarts entre la moyenne sur 10 jours et le maximum
     des VCN10, sur la séquence la plus longue sous ce seuil

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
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
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           Q10JNA
            ╷
            ├── nanmax(Q10JNA)
            │   └─ Maximum de Q10JNA, pris comme seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            ▼
           max-Q10JNA
            ╷
            ├── deficit_volume(Q10J)
            │   │  sous max-Q10JNA
            │   └─ Somme des écarts entre max-Q10JNA et Q10J sur la plus
            │      longue période sous max-Q10JNA
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           vdxLF-Q10JNA
            ╷
            ├── nanmedian(vdxLF-Q10JNA)
            │   └─ Médiane inter-annuelle
            │    ◦ Aucune agrégation temporelle
            ▼
           median-vdxLF-Q10JNA

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/low-flows/scalar/median-vdxLF-Q10JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:40086cdfe6782babaa4ca85b295b50344c8847c0</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-vdxLF-Q10JNA"><code>median-vdxLF-Q10JNA</code></a></dt><dd><span lang="en">Inter-annual median of the deficit volume of low flows</span><span lang="fr">Médiane inter-annuelle des volumes de déficit des basses eaux</span><span class="u">hm³</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/median-vdxLF-Q10JNA.yaml) &middot; [back to the catalogue](../catalogue.md)
