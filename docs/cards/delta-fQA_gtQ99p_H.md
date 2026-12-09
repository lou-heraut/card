---
hide:
  - toc
---

# `delta-fQA_gtQ99p_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-fQA_gtQ99p_H           Average change of the annual frequency of  │
  │                            exceeding Q01 between the target horizon and  │
  │                                                       historical period  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Annual frequency of exceeding Q &gt; Q01, where Q01 is the flow exceeded 1 %
     of the time, extracted from the ranked flow curve

     phenomenon ─ high flows
         season ─ annual
           form ─ scalar
           unit ─ without unit
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile at the 1 % exceedance probability, taken as the
            │      threshold
            │    ◦ A single value, repeated over the whole record
            │    ◦ Cut beyond 10 missing years
            ▼
           Q99p
            ╷
            ├── exceedance_frequency(QJ)
            │   │  below Q99p
            │   └─ Ratio of the number of days with flow exceeding Q99p to the
            │      number of days in the year
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Adaptive window, specific to each series
            ▼
           fQA_gtQ99p
            ╷
            ├── delta(fQA_gtQ99p, date)
            │   │  relative=False
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-fQA_gtQ99p

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/scalar/delta-fQA_gtQ99p_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:8625b2d81ca0bea92a5ce3fd6c6a9cfc9d9cc6a0</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-fQA_gtQ99p_H        Changement moyen de la fréquence annuelle de  │
  │                          dépassement du Q01 entre l'horizon cible et la  │
  │                                                      période historique  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Fréquence annuelle de dépassement de Q &gt; Q01, Q01 est le débit dépassé 1
     % du temps, extrait de la courbe des débits classés

      phénomène ─ hautes eaux
         saison ─ annuelle
          forme ─ scalaire
          unité ─ sans unité
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── exceedance_quantile(QJ)
            │   └─ Quantile à la probabilité de dépassement de 1 %, pris comme
            │      seuil
            │    ◦ Une seule valeur, répétée sur toute la chronique
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Q99p
            ╷
            ├── exceedance_frequency(QJ)
            │   │  sous Q99p
            │   └─ Rapport du nombre de jours où le débit dépasse Q99p par le
            │      nombre de jours dans l'année
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre adaptative, propre à chaque série
            ▼
           fQA_gtQ99p
            ╷
            ├── delta(fQA_gtQ99p, date)
            │   │  relative=False
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-fQA_gtQ99p

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/high-flows/scalar/delta-fQA_gtQ99p_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:8625b2d81ca0bea92a5ce3fd6c6a9cfc9d9cc6a0</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-fQA_gtQ99p"><code>delta-fQA_gtQ99p</code></a></dt><dd><span lang="en">Average change of the annual frequency of exceeding Q01 between the target horizon and historical period</span><span lang="fr">Changement moyen de la fréquence annuelle de dépassement du Q01 entre l'horizon cible et la période historique</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/high-flows/scalar/delta-fQA_gtQ99p_H.yaml) &middot; [back to the catalogue](../catalogue.md)
