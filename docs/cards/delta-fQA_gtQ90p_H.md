---
hide:
  - toc
---

# `delta-fQA_gtQ90p_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-fQA_gtQ90p_H           Average change of the annual frequency of  │
  │                            exceeding Q10 between the target horizon and  │
  │                                                       historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual frequency of exceeding Q &gt; Q10, where Q10 is the flow exceeded 10
     % of the time, extracted from the ranked flow curve

     phenomenon ─ high flows
         season ─ annual
           form ─ scalar
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the 10 % exceedance probability, taken as the
            │      threshold
            │    ◦ A single value, repeated over the whole record
            │    ◦ Cut beyond 10 missing years
            ▼
           Q90p
            ╷
            ├── exceedance_frequency(QJ)
            │   │  below Q90p
            │   └─ Ratio of the number of days with flow exceeding Q90p to the
            │      number of days in the year
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           fQA_gtQ90p
            ╷
            ├── delta(fQA_gtQ90p, date)
            │   │  relative=False
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-fQA_gtQ90p

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/scalar/delta-fQA_gtQ90p_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6c17fd6d8ba66ddd5e0f33276499c72152de96f1</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-fQA_gtQ90p_H        Changement moyen de la fréquence annuelle de  │
  │                          dépassement du Q10 entre l'horizon cible et la  │
  │                                                      période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Fréquence annuelle de dépassement de Q &gt; Q10, Q10 est le débit dépassé 10
     % du temps, extrait de la courbe des débits classés

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 10 %, pris
            │      comme seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q90p
            ╷
            ├── exceedance_frequency(QJ)
            │   │  sous Q90p
            │   └─ Rapport du nombre de jours où le débit dépasse Q90p par le
            │      nombre de jours dans l'année
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           fQA_gtQ90p
            ╷
            ├── delta(fQA_gtQ90p, date)
            │   │  relative=False
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-fQA_gtQ90p

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/scalar/delta-fQA_gtQ90p_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:6c17fd6d8ba66ddd5e0f33276499c72152de96f1</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-fQA_gtQ90p"><code>delta-fQA_gtQ90p</code></a></dt><dd><span lang="en">Average change of the annual frequency of exceeding Q10 between the target horizon and historical period</span><span lang="fr">Changement moyen de la fréquence annuelle de dépassement du Q10 entre l'horizon cible et la période historique</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/scalar/delta-fQA_gtQ90p_H.yaml) &middot; [back to the catalogue](../catalogue.md)
