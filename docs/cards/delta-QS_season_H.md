---
hide:
  - toc
---

# `delta-QS_season_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-QS_season_H                                            4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ delta-QS_DJF
       Average change of average daily flows for each winter between the
       target horizon and historical period
       Months of December, January, and February

     ◇ delta-QS_MAM
       Average change of average daily flows for each spring between the
       target horizon and historical period
       Months of March, April, and May

     ◇ delta-QS_JJA
       Average change of average daily flows for each summer between the
       target horizon and historical period
       Months of June, July, and August

     ◇ delta-QS_SON
       Average change of average daily flows for each autumn between the
       target horizon and historical period
       Months of September, October, and November

     phenomenon ─ mean flows
         season ─ by season
           form ─ scalar
           unit ─ %
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QS
            ╷
            ├── delta-QS_DJF = delta(QS_DJF, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QS_MAM = delta(QS_MAM, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QS_JJA = delta(QS_JJA, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QS_SON = delta(QS_SON, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-QS_DJF, delta-QS_MAM, delta-QS_JJA, delta-QS_SON

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/scalar/delta-QS_season_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:733f24f1eea02763585648a2a5690990f730d1bc</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-QS_season_H                                            4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ delta-QS_DJF
       Changement moyen de la moyenne des débits journaliers de chaque hiver
       entre l'horizon cible et la période historique
       Mois de décembre, janvier et février

     ◇ delta-QS_MAM
       Changement moyen de la moyenne des débits journaliers de chaque
       printemps entre l'horizon cible et la période historique
       Mois de mars, avril et mai

     ◇ delta-QS_JJA
       Changement moyen de la moyenne des débits journaliers de chaque été
       entre l'horizon cible et la période historique
       Mois de juin, juillet et août

     ◇ delta-QS_SON
       Changement moyen de la moyenne des débits journaliers de chaque automne
       entre l'horizon cible et la période historique
       Mois de septembre, octobre et novembre

      phénomène ─ moyennes eaux
         saison ─ par saison
          forme ─ scalaire
          unité ─ %
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QS
            ╷
            ├── delta-QS_DJF = delta(QS_DJF, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QS_MAM = delta(QS_MAM, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QS_JJA = delta(QS_JJA, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QS_SON = delta(QS_SON, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-QS_DJF, delta-QS_MAM, delta-QS_JJA, delta-QS_SON

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/scalar/delta-QS_season_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:733f24f1eea02763585648a2a5690990f730d1bc</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-QS_DJF"><code>delta-QS_DJF</code></a></dt><dd><span lang="en">Average change of average daily flows for each winter between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque hiver entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QS_MAM"><code>delta-QS_MAM</code></a></dt><dd><span lang="en">Average change of average daily flows for each spring between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque printemps entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QS_JJA"><code>delta-QS_JJA</code></a></dt><dd><span lang="en">Average change of average daily flows for each summer between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque été entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QS_SON"><code>delta-QS_SON</code></a></dt><dd><span lang="en">Average change of average daily flows for each autumn between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque automne entre l'horizon cible et la période historique</span><span class="u">%</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/scalar/delta-QS_season_H.yaml) &middot; [back to the catalogue](../catalogue.md)
