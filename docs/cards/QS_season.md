---
hide:
  - toc
---

# `QS_season`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QS_season                                                    4 outputs  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ QS_DJF
       Average daily flows for each winter
       Months of December, January, and February

     ◇ QS_MAM
       Average daily flows for each spring
       Months of March, April, and May

     ◇ QS_JJA
       Average daily flows for each summer
       Months of June, July, and August

     ◇ QS_SON
       Average daily flows for each autumn
       Months of September, October, and November

     phenomenon ─ mean flows
         season ─ by season
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per season of each year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           QS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/QS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:1970dfe979a85b08d64754f2921495f910247d50</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QS_season                                                    4 sorties  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     ◇ QS_DJF
       Moyenne des débits journaliers de chaque hiver
       Mois de décembre, janvier et février

     ◇ QS_MAM
       Moyenne des débits journaliers de chaque printemps
       Mois de mars, avril et mai

     ◇ QS_JJA
       Moyenne des débits journaliers de chaque été
       Mois de juin, juillet et août

     ◇ QS_SON
       Moyenne des débits journaliers de chaque automne
       Mois de septembre, octobre et novembre

      phénomène ─ moyennes eaux
         saison ─ par saison
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par saison de chaque année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           QS

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/QS_season.yaml
  https://archive.softwareheritage.org/swh:1:cnt:1970dfe979a85b08d64754f2921495f910247d50</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#QS_DJF"><code>QS_DJF</code></a></dt><dd><span lang="en">Average daily flows for each winter</span><span lang="fr">Moyenne des débits journaliers de chaque hiver</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QS_MAM"><code>QS_MAM</code></a></dt><dd><span lang="en">Average daily flows for each spring</span><span lang="fr">Moyenne des débits journaliers de chaque printemps</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QS_JJA"><code>QS_JJA</code></a></dt><dd><span lang="en">Average daily flows for each summer</span><span lang="fr">Moyenne des débits journaliers de chaque été</span><span class="u">m³·s⁻¹</span></dd><dt><a href="../../catalogue/#QS_SON"><code>QS_SON</code></a></dt><dd><span lang="en">Average daily flows for each autumn</span><span lang="fr">Moyenne des débits journaliers de chaque automne</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/series/QS_season.yaml) &middot; [back to the catalogue](../catalogue.md)
