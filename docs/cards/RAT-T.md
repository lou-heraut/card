---
hide:
  - toc
---

# `RAT-T`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RAT-T                     Robustness test to air temperature variation  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     True when the model bias is correlated with air temperature, in the sense
     of a Spearman correlation significant at the 5 % level: performance then
     depends on that variable, so the model does not behave the same
     everywhere

         season ─ annual
           form ─ scalar
        purpose ─ climate sensitivity
           unit ─ bool
         inputs ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹], TJ_obs [°C]

            ╷
            ├── BiasA = bias(QJ_obs, QJ_sim)
            │   └─ Relative bias of simulated vs observed flow
            ├── TA = nanmean(TJ_obs)
            │   └─ Mean air temperature
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Window from 09-01 to 08-31
            ▼
           BiasA, TA
            ╷
            ├── RAT(BiasA, TA)
            │   └─ RAT with a 5 % significance level
            │    ◦ No temporal aggregation
            ▼
           RAT-T

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/RAT-T.yaml
  https://archive.softwareheritage.org/swh:1:cnt:29125a3bf1dee39512f15853db2953f77e73712e</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  RAT-T       Test de robustesse à une variation de température de l'air  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Vrai quand le biais du modèle est corrélé à la température de l'air, au
     sens d'une corrélation de Spearman significative au seuil de 5 % : la
     performance dépend alors de cette variable, donc le modèle ne se comporte
     pas de la même façon partout

         saison ─ annuelle
          forme ─ scalaire
       finalité ─ sensibilité climatique
          unité ─ bool
        entrées ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹], TJ_obs [°C]

            ╷
            ├── BiasA = bias(QJ_obs, QJ_sim)
            │   └─ Biais relatif entre débits simulés et observés
            ├── TA = nanmean(TJ_obs)
            │   └─ Température moyenne de l'air
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓┃▓▓▓▓▓▓▓▓▓▓▓
            │      Fenêtre du 01-09 au 31-08
            ▼
           BiasA, TA
            ╷
            ├── RAT(BiasA, TA)
            │   └─ RAT avec un seuil de significativité de 5 %
            │    ◦ Aucune agrégation temporelle
            ▼
           RAT-T

  ──────────────────────────────────────────────────────────────────────────
  v3.0   flow/climate-sensitivity/scalar/RAT-T.yaml
  https://archive.softwareheritage.org/swh:1:cnt:29125a3bf1dee39512f15853db2953f77e73712e</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#RAT-T"><code>RAT-T</code></a></dt><dd><span lang="en">Robustness test to air temperature variation</span><span lang="fr">Test de robustesse à une variation de température de l'air</span><span class="u">bool</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/climate-sensitivity/scalar/RAT-T.yaml) &middot; [back to the catalogue](../catalogue.md)
