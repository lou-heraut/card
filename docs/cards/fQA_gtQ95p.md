---
hide:
  - toc
---

# `fQA_gtQ95p`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fQA_gtQ95p                           Annual frequency of exceeding Q05  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual frequency of exceeding Q &gt; Q05, where Q05 is the flow exceeded 5 %
     of the time, extracted from the ranked flow curve

     phenomenon ─ high flows
         season ─ annual
           form ─ series
           unit ─ without unit
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the 5 % exceedance probability, taken as the
            │      threshold
            │    ◦ A single value, repeated over the whole record
            │    ◦ Cut beyond 10 missing years
            ▼
           Q95p
            ╷
            ├── exceedance_frequency(QJ)
            │   │  below Q95p
            │   └─ Ratio of the number of days with flow exceeding Q95p to the
            │      number of days in the year
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           fQA_gtQ95p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/fQA_gtQ95p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:091489b8d86a2ba34f1e20e663af2e1eba0d50f3</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  fQA_gtQ95p                    Fréquence annuelle de dépassement du Q05  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Fréquence annuelle de dépassement de Q &gt; Q05, Q05 est le débit dépassé 5
     % du temps, extrait de la courbe des débits classés

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ série
          unité ─ sans unité
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 5 %, pris comme
            │      seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q95p
            ╷
            ├── exceedance_frequency(QJ)
            │   │  sous Q95p
            │   └─ Rapport du nombre de jours où le débit dépasse Q95p par le
            │      nombre de jours dans l'année
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           fQA_gtQ95p

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/series/fQA_gtQ95p.yaml
  https://archive.softwareheritage.org/swh:1:cnt:091489b8d86a2ba34f1e20e663af2e1eba0d50f3</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#fQA_gtQ95p"><code>fQA_gtQ95p</code></a></dt><dd><span lang="en">Annual frequency of exceeding Q05</span><span lang="fr">Fréquence annuelle de dépassement du Q05</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/series/fQA_gtQ95p.yaml) &middot; [back to the catalogue](../catalogue.md)
