---
hide:
  - toc
---

# `QM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QM_month                                                    12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ QM_jan
       Average daily discharge for each January

     ◇ QM_feb
       Average daily discharge for each February

     ◇ QM_mar
       Average daily discharge for each March

     ◇ QM_apr
       Average daily discharge for each April

     ◇ QM_may
       Average daily discharge for each May

     ◇ QM_jun
       Average daily discharge for each June

     ◇ QM_jul
       Average daily discharge for each July

     ◇ QM_aug
       Average daily discharge for each August

     ◇ QM_sep
       Average daily discharge for each September

     ◇ QM_oct
       Average daily discharge for each October

     ◇ QM_nov
       Average daily discharge for each November

     ◇ QM_dec
       Average daily discharge for each December

     phenomenon ─ mean flows
         season ─ by month
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/QM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c5961b3295085724a61040f7e738ea82a4863f60</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QM_month                                                    12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ QM_jan
       Moyenne des débits journaliers de chaque janvier

     ◇ QM_feb
       Moyenne des débits journaliers de chaque février

     ◇ QM_mar
       Moyenne des débits journaliers de chaque mars

     ◇ QM_apr
       Moyenne des débits journaliers de chaque avril

     ◇ QM_may
       Moyenne des débits journaliers de chaque mai

     ◇ QM_jun
       Moyenne des débits journaliers de chaque juin

     ◇ QM_jul
       Moyenne des débits journaliers de chaque juillet

     ◇ QM_aug
       Moyenne des débits journaliers de chaque août

     ◇ QM_sep
       Moyenne des débits journaliers de chaque septembre

     ◇ QM_oct
       Moyenne des débits journaliers de chaque octobre

     ◇ QM_nov
       Moyenne des débits journaliers de chaque novembre

     ◇ QM_dec
       Moyenne des débits journaliers de chaque décembre

      phénomène ─ moyennes eaux
         saison ─ par mois
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/QM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c5961b3295085724a61040f7e738ea82a4863f60</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#QM_jan"><code>QM_jan</code></a></dt><dd><span lang="en">Average daily discharge for each January</span><span lang="fr">Moyenne des débits journaliers de chaque janvier</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_feb"><code>QM_feb</code></a></dt><dd><span lang="en">Average daily discharge for each February</span><span lang="fr">Moyenne des débits journaliers de chaque février</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_mar"><code>QM_mar</code></a></dt><dd><span lang="en">Average daily discharge for each March</span><span lang="fr">Moyenne des débits journaliers de chaque mars</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_apr"><code>QM_apr</code></a></dt><dd><span lang="en">Average daily discharge for each April</span><span lang="fr">Moyenne des débits journaliers de chaque avril</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_may"><code>QM_may</code></a></dt><dd><span lang="en">Average daily discharge for each May</span><span lang="fr">Moyenne des débits journaliers de chaque mai</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_jun"><code>QM_jun</code></a></dt><dd><span lang="en">Average daily discharge for each June</span><span lang="fr">Moyenne des débits journaliers de chaque juin</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_jul"><code>QM_jul</code></a></dt><dd><span lang="en">Average daily discharge for each July</span><span lang="fr">Moyenne des débits journaliers de chaque juillet</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_aug"><code>QM_aug</code></a></dt><dd><span lang="en">Average daily discharge for each August</span><span lang="fr">Moyenne des débits journaliers de chaque août</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_sep"><code>QM_sep</code></a></dt><dd><span lang="en">Average daily discharge for each September</span><span lang="fr">Moyenne des débits journaliers de chaque septembre</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_oct"><code>QM_oct</code></a></dt><dd><span lang="en">Average daily discharge for each October</span><span lang="fr">Moyenne des débits journaliers de chaque octobre</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_nov"><code>QM_nov</code></a></dt><dd><span lang="en">Average daily discharge for each November</span><span lang="fr">Moyenne des débits journaliers de chaque novembre</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QM_dec"><code>QM_dec</code></a></dt><dd><span lang="en">Average daily discharge for each December</span><span lang="fr">Moyenne des débits journaliers de chaque décembre</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/series/QM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
