---
hide:
  - toc
---

# `QS_JJASO`

The card as `card.info()` prints it, as `card4r` prints it, and as card-api serves it. One drawing, read in three places.

<div class="cat-controls cat-controls--lang">
<label>labels<select id="cat-lang"><option value="en">English</option><option value="fr">Français</option></select></label>
</div>

<pre class="fig" lang="en" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QS_JJASO              Annual mean daily discharge from June to October  │
  ╰──────────────────────────────────────────────────────────────────────────╯

     phenomenon ─ mean flows
         season ─ summer
           form ─ series
           unit ─ m³·s⁻¹
          input ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Mean
            │    ◦ One value per year
            │    ◦ At most 3 % missing
            │    ◦ Cut beyond 10 missing years
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ···············┃▓▓▓▓▓▓▓▓▓▓▓▓▓┃······
            │      Partial window, from 06-01 to 10-31
            ▼
           QS_JJASO

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/QS_JJASO.yaml
  https://archive.softwareheritage.org/swh:1:cnt:fd4c542a78fc2ba7afdd263462d712b3732d5593</pre>
<pre class="fig" lang="fr" data-search-exclude>  ╭──────────────────────────────────────────────────────────────────────────╮
  │  QS_JJASO        Moyenne annuelle du débit journalier de juin à octobre  │
  ╰──────────────────────────────────────────────────────────────────────────╯

      phénomène ─ moyennes eaux
         saison ─ estivale
          forme ─ série
          unité ─ m³·s⁻¹
         entrée ─ QJ [m³·s⁻¹]

            ╷
            ├── nanmean(QJ)
            │   └─ Moyenne
            │    ◦ Une valeur par année
            │    ◦ Au plus 3 % de lacunes
            │    ◦ Coupée au-delà de 10 années manquantes
            │    ◦ J  F  M  A  M  J  J  A  S  O  N  D  
            │      ···············┃▓▓▓▓▓▓▓▓▓▓▓▓▓┃······
            │      Fenêtre partielle, du 01-06 au 31-10
            ▼
           QS_JJASO

  ──────────────────────────────────────────────────────────────────────────
  v2.0   flow/mean-flows/series/QS_JJASO.yaml
  https://archive.softwareheritage.org/swh:1:cnt:fd4c542a78fc2ba7afdd263462d712b3732d5593</pre>

**Variables produced**

<dl class="card-vars"><dt><a href="../../catalogue/#QS_JJASO"><code>QS_JJASO</code></a></dt><dd><span lang="en">Annual mean daily discharge from June to October</span><span lang="fr">Moyenne annuelle du débit journalier de juin à octobre</span><span class="u">m³·s⁻¹</span></dd></dl>

[The card itself, on GitHub](https://github.com/lou-heraut/card/blob/main/src/card/cards/flow/mean-flows/series/QS_JJASO.yaml) &middot; [back to the catalogue](../catalogue.md)
