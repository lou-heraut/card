---
hide:
  - toc
---

# `KGEsqrt-Gupta`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  KGEsqrt-Gupta        Kling-Gupta Efficiency of the square root of data  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Similar to KGE (version of Gupta et al. 2009), this score gives
     equivalent weight across the entire range of the evaluated variable.

         season ─ record
           form ─ scalar
        purpose ─ model performance
           unit ─ without unit
         inputs ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹]

            ╷
            ├── KGE_sqrt(QJ_obs, QJ_sim)
            │   └─ Square root of simulated and reference data, then KGE
            │      calculation
            │    ◦ No temporal aggregation
            │    ◦ Cut beyond 10 missing years
            ▼
           KGEsqrt-Gupta

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/model-performance/scalar/KGEsqrt-Gupta.yaml
  https://archive.softwareheritage.org/swh:1:cnt:e00a6ab8ccc9d0ed18164842b6c943ef5f0607f4</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  KGEsqrt-Gupta     Coefficient d'efficience de Kling-Gupta de la racine  │
  │                                                      carrée des données  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Identique au KGE (version de Gupta et al. 2009), ce score donne cependant
     un poids équivalent sur l'ensemble de la plage de variation de la
     variable évaluée.

         saison ─ chronique
          forme ─ scalaire
       finalité ─ performance de modèle
          unité ─ sans unité
        entrées ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹]

            ╷
            ├── KGE_sqrt(QJ_obs, QJ_sim)
            │   └─ Racine carrée des données simulées et de référence puis KGE
            │    ◦ Aucune agrégation temporelle
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           KGEsqrt-Gupta

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/model-performance/scalar/KGEsqrt-Gupta.yaml
  https://archive.softwareheritage.org/swh:1:cnt:e00a6ab8ccc9d0ed18164842b6c943ef5f0607f4</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#KGEsqrt-Gupta"><code>KGEsqrt-Gupta</code></a></dt><dd><span lang="en">Kling-Gupta Efficiency of the square root of data</span><span lang="fr">Coefficient d'efficience de Kling-Gupta de la racine carrée des données</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/model-performance/scalar/KGEsqrt-Gupta.yaml) &middot; [back to the catalogue](../catalogue.md)
