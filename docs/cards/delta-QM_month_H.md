---
hide:
  - toc
---

# `delta-QM_month_H`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-QM_month_H                                            12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ delta-QM_jan
       Average change of average daily discharge for each January between the
       target horizon and historical period

     ◇ delta-QM_feb
       Average change of average daily discharge for each February between the
       target horizon and historical period

     ◇ delta-QM_mar
       Average change of average daily discharge for each March between the
       target horizon and historical period

     ◇ delta-QM_apr
       Average change of average daily discharge for each April between the
       target horizon and historical period

     ◇ delta-QM_may
       Average change of average daily discharge for each May between the
       target horizon and historical period

     ◇ delta-QM_jun
       Average change of average daily discharge for each June between the
       target horizon and historical period

     ◇ delta-QM_jul
       Average change of average daily discharge for each July between the
       target horizon and historical period

     ◇ delta-QM_aug
       Average change of average daily discharge for each August between the
       target horizon and historical period

     ◇ delta-QM_sep
       Average change of average daily discharge for each September between
       the target horizon and historical period

     ◇ delta-QM_oct
       Average change of average daily discharge for each October between the
       target horizon and historical period

     ◇ delta-QM_nov
       Average change of average daily discharge for each November between the
       target horizon and historical period

     ◇ delta-QM_dec
       Average change of average daily discharge for each December between the
       target horizon and historical period

     phenomenon ─ mean flows
         season ─ by month
           form ─ scalar
           unit ─ %
         inputs ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QM
            ╷
            ├── delta-QM_jan = delta(QM_jan, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_feb = delta(QM_feb, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_mar = delta(QM_mar, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_apr = delta(QM_apr, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_may = delta(QM_may, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_jun = delta(QM_jun, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_jul = delta(QM_jul, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_aug = delta(QM_aug, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_sep = delta(QM_sep, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_oct = delta(QM_oct, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_nov = delta(QM_nov, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            ├── delta-QM_dec = delta(QM_dec, date)
            │   │  relative=True
            │   │  from ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calculation of the average change between the historical
            │      period and the target horizon
            │    ◦ No temporal aggregation
            ▼
           delta-QM_jan, delta-QM_feb, delta-QM_mar, delta-QM_apr,
           delta-QM_may, delta-QM_jun, delta-QM_jul, delta-QM_aug,
           delta-QM_sep, delta-QM_oct, delta-QM_nov, delta-QM_dec

     ◇ compares two windows, supplied as columns:
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/scalar/delta-QM_month_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:7886a1a7985efd20bb1b1b2ee1063cdf34df31ea</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  delta-QM_month_H                                            12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ delta-QM_jan
       Changement moyen de la moyenne des débits journaliers de chaque janvier
       entre l'horizon cible et la période historique

     ◇ delta-QM_feb
       Changement moyen de la moyenne des débits journaliers de chaque février
       entre l'horizon cible et la période historique

     ◇ delta-QM_mar
       Changement moyen de la moyenne des débits journaliers de chaque mars
       entre l'horizon cible et la période historique

     ◇ delta-QM_apr
       Changement moyen de la moyenne des débits journaliers de chaque avril
       entre l'horizon cible et la période historique

     ◇ delta-QM_may
       Changement moyen de la moyenne des débits journaliers de chaque mai
       entre l'horizon cible et la période historique

     ◇ delta-QM_jun
       Changement moyen de la moyenne des débits journaliers de chaque juin
       entre l'horizon cible et la période historique

     ◇ delta-QM_jul
       Changement moyen de la moyenne des débits journaliers de chaque juillet
       entre l'horizon cible et la période historique

     ◇ delta-QM_aug
       Changement moyen de la moyenne des débits journaliers de chaque août
       entre l'horizon cible et la période historique

     ◇ delta-QM_sep
       Changement moyen de la moyenne des débits journaliers de chaque
       septembre entre l'horizon cible et la période historique

     ◇ delta-QM_oct
       Changement moyen de la moyenne des débits journaliers de chaque octobre
       entre l'horizon cible et la période historique

     ◇ delta-QM_nov
       Changement moyen de la moyenne des débits journaliers de chaque
       novembre entre l'horizon cible et la période historique

     ◇ delta-QM_dec
       Changement moyen de la moyenne des débits journaliers de chaque
       décembre entre l'horizon cible et la période historique

      phénomène ─ moyennes eaux
         saison ─ par mois
          forme ─ scalaire
          unité ─ %
        entrées ─ QJ [m³·s⁻¹], ref_start, ref_end, horizon_start, horizon_end

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QM
            ╷
            ├── delta-QM_jan = delta(QM_jan, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_feb = delta(QM_feb, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_mar = delta(QM_mar, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_apr = delta(QM_apr, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_may = delta(QM_may, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_jun = delta(QM_jun, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_jul = delta(QM_jul, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_aug = delta(QM_aug, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_sep = delta(QM_sep, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_oct = delta(QM_oct, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_nov = delta(QM_nov, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            ├── delta-QM_dec = delta(QM_dec, date)
            │   │  relative=True
            │   │  d'après ref_start, ref_end, horizon_start, horizon_end
            │   └─ Calcul du changement moyen entre la période historique et
            │      l'horizon cible
            │    ◦ Aucune agrégation temporelle
            ▼
           delta-QM_jan, delta-QM_feb, delta-QM_mar, delta-QM_apr,
           delta-QM_may, delta-QM_jun, delta-QM_jul, delta-QM_aug,
           delta-QM_sep, delta-QM_oct, delta-QM_nov, delta-QM_dec

     ◇ compare deux fenêtres, fournies en colonnes :
       ├─ ref_start ─── ref_end ─┤
                           ├─ horizon_start ─── horizon_end ─┤

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/scalar/delta-QM_month_H.yaml
  https://archive.softwareheritage.org/swh:1:cnt:7886a1a7985efd20bb1b1b2ee1063cdf34df31ea</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#delta-QM_jan"><code>delta-QM_jan</code></a></dt><dd><span lang="en">Average change of average daily discharge for each January between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque janvier entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_feb"><code>delta-QM_feb</code></a></dt><dd><span lang="en">Average change of average daily discharge for each February between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque février entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_mar"><code>delta-QM_mar</code></a></dt><dd><span lang="en">Average change of average daily discharge for each March between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque mars entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_apr"><code>delta-QM_apr</code></a></dt><dd><span lang="en">Average change of average daily discharge for each April between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque avril entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_may"><code>delta-QM_may</code></a></dt><dd><span lang="en">Average change of average daily discharge for each May between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque mai entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_jun"><code>delta-QM_jun</code></a></dt><dd><span lang="en">Average change of average daily discharge for each June between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque juin entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_jul"><code>delta-QM_jul</code></a></dt><dd><span lang="en">Average change of average daily discharge for each July between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque juillet entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_aug"><code>delta-QM_aug</code></a></dt><dd><span lang="en">Average change of average daily discharge for each August between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque août entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_sep"><code>delta-QM_sep</code></a></dt><dd><span lang="en">Average change of average daily discharge for each September between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque septembre entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_oct"><code>delta-QM_oct</code></a></dt><dd><span lang="en">Average change of average daily discharge for each October between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque octobre entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_nov"><code>delta-QM_nov</code></a></dt><dd><span lang="en">Average change of average daily discharge for each November between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque novembre entre l'horizon cible et la période historique</span><span class="u">%</span></dd><dt><a href="../../catalogue/#delta-QM_dec"><code>delta-QM_dec</code></a></dt><dd><span lang="en">Average change of average daily discharge for each December between the target horizon and historical period</span><span lang="fr">Changement moyen de la moyenne des débits journaliers de chaque décembre entre l'horizon cible et la période historique</span><span class="u">%</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/scalar/delta-QM_month_H.yaml) &middot; [back to the catalogue](../catalogue.md)
