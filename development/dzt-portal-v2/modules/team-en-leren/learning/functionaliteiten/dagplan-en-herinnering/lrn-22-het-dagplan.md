# LRN-22 Het dagplan van de stagiair

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie op stage is, krijgt elke werkdag een plan: 's ochtends leren (Week 0 zolang die niet af is, het eerste ongelezen stuk, één losse opdracht), 's middags werk dat DZT verder helpt (eigen tickets en projecttaken, anders de bovenste pooltaak, anders een vaste klus die rouleert, plus wat de begeleider toevoegde). Wat niet af is, staat de volgende werkdag weer op het plan met "van gisteren" of "sinds <dag>".
- **Stand in v1:** aan voor wie `heeftDagplan` geeft: de rol `stagiair` of `learning.op_stage` (route `it`, `dev` of `basis` met `stage = true`) (`learning/dagplan.mjs:54-56`, `migraties/1312-stage-route-basis.sql:4-5`). De middag komt uit `mijnWerk` als de flag van Werk aan staat, anders rechtstreeks uit Linear (`learning/dagplan.mjs:97-118`) `[gecontroleerd]`.
- **Wie:** de stagiair, zijn begeleider en de eigenaar zien het (RLS `lezen` op `learning.dagtaak`, `migraties/995-dagplan.sql:26`).
- **Schermen:** de kaart Vandaag op het startscherm (`learning.js:278`, `learning.js:415-457`); per stagiair in `#overzicht` (`learning.js:825`); Home in het portaal en Je dag in Command lezen hetzelfde plan (modules Home en Command).
- **Routes, functie of taak:** `dagplan` (`learning/dagplan.mjs:62-143`), via `planVan` in `GET /api/learning` (`learning/routes.mjs:87`, `learning/routes.mjs:166`, `learning/routes.mjs:213`).
- **Regels:**
  - Het plan is afgeleid; `learning.dagtaak` bewaart alleen wat ermee gebeurde (afgevinkt, weggehaald, toegevoegd) (`learning/dagplan.mjs:6-7`, `migraties/995-dagplan.sql:1-4`).
  - Geen werkdag = geen plan (`learning/dagplan.mjs:63`). "Sinds" begint nooit voor 27 oktober 2026 (`learning/dagplan.mjs:29`, `learning/dagplan.mjs:51`).
  - Eén leertaak en één losse opdracht per dag (`learning/dagplan.mjs:75-77`, `learning/dagplan.mjs:85-91`). De geschatte tijd: leren 120 minuten, 90 als er ook een losse opdracht is; losse opdracht 30; Week 0 60; ticket 60 (`learning/dagplan.mjs:25`, `learning/dagplan.mjs:90-91`, `learning/dagplan.mjs:104`).
  - Een ticket krijgt de sleutel `linear:<sleutel>:<dag>` of `werk:<sleutel>:<dag>`, zodat afvinken voor die dag geldt (`learning/dagplan.mjs:94-105`).
  - De vaste klus rouleert over vier klussen; hij komt niet als de begeleider de middag zelf vulde of er een ticket is (`learning/dagplan.mjs:32-37`, `learning/dagplan.mjs:121-134`).
  - Valt Linear weg, dan een melding en alleen die bron niet (`learning/dagplan.mjs:113-114`).
  - De naam in de taak "Meelopen met ..." staat hard in de code (`learning/dagplan.mjs:41`; namen niet overgenomen).
- **Gegevens:** leest `learning.dagtaak`, `learning.stuk`, `learning.extra`, `learning.week0`, `gebruiker`; via `werk/` de tickets en projecttaken; via `werk/stagepool.mjs` de pool.
- **Toets:** `learning/toets.mjs:701` (het dagplan).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dagplan`, `heeftDagplan`, `taakIn`, `label` | `learning/dagplan.mjs:62`, `learning/dagplan.mjs:54`, `learning/dagplan.mjs:146`, `learning/dagplan.mjs:49` |
| `KLUSSEN`, `UREN`, `OCHTEND`, `WEEK0_TAAK` | `learning/dagplan.mjs:32`, `learning/dagplan.mjs:39`, `learning/dagplan.mjs:40`, `learning/dagplan.mjs:25` |
| `learning.op_stage` | `migraties/1312-stage-route-basis.sql:4` |
| `dagplanKaart` | `learning.js:415` |
