---
hide:
  - toc
---

# `ETPM_month`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  ETPM_month                                                  12 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ ETPM_jan
       Cumulative potential evapotranspiration for each January

     ◇ ETPM_feb
       Cumulative potential evapotranspiration for each February

     ◇ ETPM_mar
       Cumulative potential evapotranspiration for each March

     ◇ ETPM_apr
       Cumulative potential evapotranspiration for each April

     ◇ ETPM_may
       Cumulative potential evapotranspiration for each May

     ◇ ETPM_jun
       Cumulative potential evapotranspiration for each June

     ◇ ETPM_jul
       Cumulative potential evapotranspiration for each July

     ◇ ETPM_aug
       Cumulative potential evapotranspiration for each August

     ◇ ETPM_sep
       Cumulative potential evapotranspiration for each September

     ◇ ETPM_oct
       Cumulative potential evapotranspiration for each October

     ◇ ETPM_nov
       Cumulative potential evapotranspiration for each November

     ◇ ETPM_dec
       Cumulative potential evapotranspiration for each December

     phenomenon ─ evaporative demand
         season ─ by month
           form ─ series
           unit ─ mm
          input ─ ETPJ [mm]

            ╷
            ├── nansum_strict(ETPJ)
            │   └─ Sum
            │    ◦ One value per month of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           ETPM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   evapotranspiration/evaporative-demand/series/ETPM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c4f9c518dbd05362f58955ccda8bbcac23f1ba01</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  ETPM_month                                                  12 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ ETPM_jan
       Cumul de l'évapotranspiration potentielle de chaque janvier

     ◇ ETPM_feb
       Cumul de l'évapotranspiration potentielle de chaque février

     ◇ ETPM_mar
       Cumul de l'évapotranspiration potentielle de chaque mars

     ◇ ETPM_apr
       Cumul de l'évapotranspiration potentielle de chaque avril

     ◇ ETPM_may
       Cumul de l'évapotranspiration potentielle de chaque mai

     ◇ ETPM_jun
       Cumul de l'évapotranspiration potentielle de chaque juin

     ◇ ETPM_jul
       Cumul de l'évapotranspiration potentielle de chaque juillet

     ◇ ETPM_aug
       Cumul de l'évapotranspiration potentielle de chaque août

     ◇ ETPM_sep
       Cumul de l'évapotranspiration potentielle de chaque septembre

     ◇ ETPM_oct
       Cumul de l'évapotranspiration potentielle de chaque octobre

     ◇ ETPM_nov
       Cumul de l'évapotranspiration potentielle de chaque novembre

     ◇ ETPM_dec
       Cumul de l'évapotranspiration potentielle de chaque décembre

      phénomène ─ demande évaporative
         saison ─ par mois
          forme ─ série
          unité ─ mm
         entrée ─ ETPJ [mm]

            ╷
            ├── nansum_strict(ETPJ)
            │   └─ Somme
            │    ◦ Une valeur par mois de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           ETPM

  ──────────────────────────────────────────────────────────────────────────
  v2.0   evapotranspiration/evaporative-demand/series/ETPM_month.yaml
  https://archive.softwareheritage.org/swh:1:cnt:c4f9c518dbd05362f58955ccda8bbcac23f1ba01</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#ETPM_jan"><code>ETPM_jan</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each January</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque janvier</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_feb"><code>ETPM_feb</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each February</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque février</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_mar"><code>ETPM_mar</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each March</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque mars</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_apr"><code>ETPM_apr</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each April</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque avril</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_may"><code>ETPM_may</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each May</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque mai</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_jun"><code>ETPM_jun</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each June</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque juin</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_jul"><code>ETPM_jul</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each July</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque juillet</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_aug"><code>ETPM_aug</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each August</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque août</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_sep"><code>ETPM_sep</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each September</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque septembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_oct"><code>ETPM_oct</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each October</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque octobre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_nov"><code>ETPM_nov</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each November</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque novembre</span><span class="u">mm</span></dd><dt><a href="../../catalogue/#ETPM_dec"><code>ETPM_dec</code></a></dt><dd><span lang="en">Cumulative potential evapotranspiration for each December</span><span lang="fr">Cumul de l'évapotranspiration potentielle de chaque décembre</span><span class="u">mm</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/evapotranspiration/evaporative-demand/series/ETPM_month.yaml) &middot; [back to the catalogue](../catalogue.md)
