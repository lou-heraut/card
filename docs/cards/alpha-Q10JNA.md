---
hide:
  - toc
---

# `alpha-Q10JNA`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  alpha-Q10JNA                                                 2 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ alpha-Q10JNA
       Sen's slope of the series of annual minima of 10-day mean flows (VCN10)
           unit ─ m³·s⁻¹·year⁻¹

     ◇ hyp-alpha-Q10JNA
       Mann-Kendall test result on the series of annual minima of 10-day mean
       flows (VCN10)
           unit ─ bool

     phenomenon ─ low flows
         season ─ annual
           form ─ scalar
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ 10-day centered moving average
            │    ◦ One value per day
            │    ◦ Cut beyond 10 missing years
            ▼
           Q10J
            ╷
            ├── nanmin(Q10J)
            │   └─ Minimum
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           Q10JNA
            ╷
            ├── alpha-Q10JNA = mannkendall_slope(Q10JNA)
            │   │  level=0.1
            │   └─ Sen's slope of the trend
            ├── hyp-alpha-Q10JNA = mannkendall_test(Q10JNA)
            │   └─ Significance of the trend by the Mann-Kendall test at a 10
            │      % risk level
            │    ◦ No temporal aggregation
            ▼
           alpha-Q10JNA, hyp-alpha-Q10JNA

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/scalar/alpha-Q10JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:73ecc3c17d761e5bc080c54c5e7c6e3f6d4532ac</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  alpha-Q10JNA                                                 2 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ alpha-Q10JNA
       Pente de Sen de la série des minimums annuels des débits moyens sur 10
       jours (VCN10)
          unité ─ m³·s⁻¹·an⁻¹

     ◇ hyp-alpha-Q10JNA
       Résultat du test de Mann-Kendall sur la série des minimums annuels des
       débits moyens sur 10 jours (VCN10)
          unité ─ bool

      phénomène ─ basses eaux
         saison ─ annuelle
          forme ─ scalaire
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── rollmean_center(QJ)
            │   └─ Moyenne mobile centrée sur 10 jours
            │    ◦ Une valeur par jour
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q10J
            ╷
            ├── nanmin(Q10J)
            │   └─ Minimum
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           Q10JNA
            ╷
            ├── alpha-Q10JNA = mannkendall_slope(Q10JNA)
            │   │  level=0.1
            │   └─ Pente de Sen de la tendance
            ├── hyp-alpha-Q10JNA = mannkendall_test(Q10JNA)
            │   └─ Significativité de la tendance par le test de Mann-Kendall
            │      au risque de 10 %
            │    ◦ Aucune agrégation temporelle
            ▼
           alpha-Q10JNA, hyp-alpha-Q10JNA

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/low-flows/scalar/alpha-Q10JNA.yaml
  https://archive.softwareheritage.org/swh:1:cnt:73ecc3c17d761e5bc080c54c5e7c6e3f6d4532ac</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#alpha-Q10JNA"><code>alpha-Q10JNA</code></a></dt><dd><span lang="en">Sen's slope of the series of annual minima of 10-day mean flows (VCN10)</span><span lang="fr">Pente de Sen de la série des minimums annuels des débits moyens sur 10 jours (VCN10)</span><span class="u">m³·s⁻¹·year⁻¹</span></dd><dt><a href="../../catalogue/#hyp-alpha-Q10JNA"><code>hyp-alpha-Q10JNA</code></a></dt><dd><span lang="en">Mann-Kendall test result on the series of annual minima of 10-day mean flows (VCN10)</span><span lang="fr">Résultat du test de Mann-Kendall sur la série des minimums annuels des débits moyens sur 10 jours (VCN10)</span><span class="u">bool</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/low-flows/scalar/alpha-Q10JNA.yaml) &middot; [back to the catalogue](../catalogue.md)
