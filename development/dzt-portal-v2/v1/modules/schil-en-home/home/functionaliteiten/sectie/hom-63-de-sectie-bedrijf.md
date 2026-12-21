# HOM-63 De sectie Bedrijf: geld, marketing en ritten

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Vier tegels (Geld, Bedrijf, Marketing, Ritten en bonnen) en voor de eigenaar één grafiek met gefactureerd en betaald per maand.
- **Stand in v1:** aan (`sectie/sectie.mjs:131-159`). `[gecontroleerd]`.
- **Wie:** Geld en de grafiek alleen de eigenaar; Ritten met `rit.overzicht`; Marketing volgens de rechten van de marketingroute (`sectie/sectie.mjs:134-137`).
- **Schermen:** `/#sectie/bedrijf`.
- **Routes, functie of taak:** `GET /api/sectie?naam=bedrijf`; leest intern `GET /api/facturen`, `GET /api/facturenharvest?alle=1`, `GET /api/marketing`, `GET /api/ritten` (`sectie/sectie.mjs:133-137`).
- **Regels:** Geld telt de uitgegeven facturen zonder betaaldatum plus de open facturen uit het Harvest-archief; rood als er een over de vervaldatum is, `let` als er een nog te verzenden is (`sectie/sectie.mjs:138-141`, `sectie/sectie.mjs:150-151`). De grafiek telt alleen euro en het commentaar zegt dat creditnota's niet meetellen (`sectie/sectie.mjs:142-145`). De tegel Bedrijf heeft nooit een getal (`sectie/sectie.mjs:152`). Marketing telt posts waarvan de status met `review_` begint (`sectie/sectie.mjs:146`, `sectie/sectie.mjs:153`). Ritten telt de ritten van deze maand met een reeks per week (`sectie/sectie.mjs:154`). Voor een ander dan de eigenaar is de lijst van grafieken leeg (`sectie/sectie.mjs:156-157`).
- **Gegevens:** Leest via de routes van Facturen, Marketing en Ritten; schrijft niets.
- **Toets:** `sectie/toets.mjs:81` (geld alleen voor de eigenaar; er wordt voor het team niets van facturen gelezen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bedrijf()` | `sectie/sectie.mjs:131` |
