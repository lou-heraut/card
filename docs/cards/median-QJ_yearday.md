---
hide:
  - toc
---

# `median-QJ_yearday`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-QJ_yearday       Inter-annual median daily flow regime over the  │
  │                                                            whole record  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Median flow of each calendar day over all the years of the period: the
     365 values describe the median hydrological regime

     phenomenon ─ mean flows
         season ─ record
           form ─ curve
           unit ─ m³·s⁻¹
         inputs ─ QJ [m³·s⁻¹], period_start, period_end (optional)

            ╷
            ├── nanmedian(QJ)
            │   │  restricted to the requested period
            │   │  from date, period_start, period_end
            │   └─ Median
            │    ◦ One value per day of year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            ▼
           median-QJ_yearday

  ──────────────────────────────────────────────────────────────────────────
  v4.0   flow/mean-flows/curve/median-QJ_yearday.yaml
  https://archive.softwareheritage.org/swh:1:cnt:f62b3f91af47e3bef1b8ec0d4c54bc4543b5240b</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  median-QJ_yearday         Régime journalier médian inter-annuel sur la  │
  │                                                       chronique entière  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     Débit médian de chaque jour calendaire sur toutes les années de la
     période : les 365 valeurs décrivent le régime hydrologique médian

      phénomène ─ moyennes eaux
         saison ─ chronique
          forme ─ courbe
          unité ─ m³·s⁻¹
        entrées ─ QJ [m³·s⁻¹], period_start, period_end (facultatifs)

            ╷
            ├── nanmedian(QJ)
            │   │  restreint à la période demandée
            │   │  d'après date, period_start, period_end
            │   └─ Médiane
            │    ◦ Une valeur par jour de l'année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            ▼
           median-QJ_yearday

  ──────────────────────────────────────────────────────────────────────────
  v4.0   flow/mean-flows/curve/median-QJ_yearday.yaml
  https://archive.softwareheritage.org/swh:1:cnt:f62b3f91af47e3bef1b8ec0d4c54bc4543b5240b</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#median-QJ_yearday"><code>median-QJ_yearday</code></a></dt><dd><span lang="en">Inter-annual median daily flow regime over the whole record</span><span lang="fr">Régime journalier médian inter-annuel sur la chronique entière</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/curve/median-QJ_yearday.yaml) &middot; [back to the catalogue](../catalogue.md)
