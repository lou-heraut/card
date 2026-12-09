---
hide:
  - toc
---

# `Bias`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Bias                                                              Bias  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Relative difference between simulated and reference data. It measures the
     mean deviation over the entire series.

         season ─ record
           form ─ scalar
        purpose ─ model performance
           unit ─ without unit
         inputs ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹]

            ╷
            ├── bias(QJ_obs, QJ_sim)
            │   └─ Bias calculation
            │    ◦ No temporal aggregation
            │    ◦ Cut beyond 10 missing years
            ▼
           Bias

  ──────────────────────────────────────────────────────────────────────────
  v1.1   flow/model-performance/scalar/Bias.yaml
  https://archive.softwareheritage.org/swh:1:cnt:79b4496c49ec1089e5b931a94d90dfc995952885</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  Bias                                                             Biais  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Différence relative entre les données simulées et de référence. Il mesure
     l'écart moyen sur l'ensemble de la série.

         saison ─ chronique
          forme ─ scalaire
       finalité ─ performance de modèle
          unité ─ sans unité
        entrées ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹]

            ╷
            ├── bias(QJ_obs, QJ_sim)
            │   └─ Calcul du Biais
            │    ◦ Aucune agrégation temporelle
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           Bias

  ──────────────────────────────────────────────────────────────────────────
  v1.1   flow/model-performance/scalar/Bias.yaml
  https://archive.softwareheritage.org/swh:1:cnt:79b4496c49ec1089e5b931a94d90dfc995952885</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#Bias"><code>Bias</code></a></dt><dd><span lang="en">Bias</span><span lang="fr">Biais</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/model-performance/scalar/Bias.yaml) &middot; [back to the catalogue](../catalogue.md)
