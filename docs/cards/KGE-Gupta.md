---
hide:
  - toc
---

# `KGE-Gupta`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  KGE-Gupta                          Kling-Gupta Performance Coefficient  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     It measures the proximity between reference and simulated data series
     based on three sub-criteria with equal weights: the correlation r, the
     ratio of standard deviations alpha and the ratio of means beta. This is
     the version of Gupta et al. (2009). The version of Kling et al. (2012)
     replaces alpha with the ratio of coefficients of variation. The
     coefficient gives strong weight to the reconstruction of high values of
     the examined variable.

         season ─ record
           form ─ scalar
        purpose ─ model performance
           unit ─ without unit
         inputs ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹]

            ╷
            ├── KGE(QJ_obs, QJ_sim)
            │   └─ Calculation of KGE-Gupta
            │    ◦ No temporal aggregation
            │    ◦ Cut beyond 10 missing years
            ▼
           KGE-Gupta

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/model-performance/scalar/KGE-Gupta.yaml
  https://archive.softwareheritage.org/swh:1:cnt:fd554a3331127a9f19571296a211b6a1b3ac965e</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  KGE-Gupta                    Coefficient de performance de Kling-Gupta  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Il mesure la proximité entre les séries de données de référence et celles
     simulées, sur la base de trois sous-critères aux pondérations identiques
     : la corrélation r, le rapport des écarts-types alpha et le rapport des
     moyennes beta. C'est la version de Gupta et al. (2009). Celle de Kling et
     al. (2012) remplace alpha par le rapport des coefficients de variation.
     Le coefficient donne un poids fort à la reconstitution des valeurs fortes
     de la variable examinée.

         saison ─ chronique
          forme ─ scalaire
       finalité ─ performance de modèle
          unité ─ sans unité
        entrées ─ QJ_obs [m³·s⁻¹], QJ_sim [m³·s⁻¹]

            ╷
            ├── KGE(QJ_obs, QJ_sim)
            │   └─ Calcul du KGE-Gupta
            │    ◦ Aucune agrégation temporelle
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           KGE-Gupta

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/model-performance/scalar/KGE-Gupta.yaml
  https://archive.softwareheritage.org/swh:1:cnt:fd554a3331127a9f19571296a211b6a1b3ac965e</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#KGE-Gupta"><code>KGE-Gupta</code></a></dt><dd><span lang="en">Kling-Gupta Performance Coefficient</span><span lang="fr">Coefficient de performance de Kling-Gupta</span><span class="u">without unit</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/model-performance/scalar/KGE-Gupta.yaml) &middot; [back to the catalogue](../catalogue.md)
