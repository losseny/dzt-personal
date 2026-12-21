# FAC-09 Het overzicht Facturen

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met de portaalfacturen en het Harvest-archief in dezelfde rijvorm: drie kaarten (Openstaand, Concepten, Betaald in het jaar), een jaargrafiek per maand (betaald en open), tabs Open, Alle facturen en Te factureren, filters op klant, project en periode, zoeken, sorteerbare kolommen, per rij de actie Betaald of Annuleer; onderaan staan de links naar de export.
- **Stand in v1:** aan. In Command op `#facturen` (`app.js:368`, menu `app.js:559`); op het portaal op `/sales#facturen`, alleen voor de eigenaar (`sales/sales.js:148`, `server.mjs:280`, `server.mjs:1550`). Op `app.dztechnologies.dev` wordt de eigenaar doorgestuurd naar `/sales` op het portaal (`app.js:114`, `app.js:117-118`, `app.js:129-133`, `app.js:136-142`). `[gecontroleerd]`.
- **Wie:** wie `factuur.lezen` heeft; de tab Te factureren en de plusknop alleen met `factuur.schrijven` (`sales/schermen.js:1522`, `sales/schermen.js:1534`); Betaald alleen met `factuur.betaling`, Annuleer alleen met `factuur.schrijven` (`sales/schermen.js:1433-1435`).
- **Schermen:** `toonFacturen` (`sales/schermen.js:1477-1562`); de tabs van Geld erboven (`sales/schermen.js:995`, `sales/schermen.js:1522`).
- **Routes, functie of taak:** leest `GET /api/facturen`, `GET /api/factureerbaar`, `GET /api/care`, `GET /api/facturenharvest?alle=1` en `GET /api/povoorstellen` (`sales/schermen.js:1478-1479`). De rekenregels in het scherm: `fxRij` (`sales/schermen.js:1334-1364`), `fxMaanden` (`sales/schermen.js:1366-1372`), `fxFilter` (`sales/schermen.js:1374-1381`), `fxBlokken` (`sales/schermen.js:1452-1458`), `fxSorteer` (`sales/schermen.js:1386-1390`), `gecrediteerdeIds` (`sales/schermen.js:1267-1271`).
- **Regels:**
  - Elke rij krijgt een stand: concept, lijkt dubbel, uitgegeven, verstuurd, te laat, betaald, gesloten (Harvest), gecrediteerd, creditnota of geannuleerd, met een vervaltekst (`sales/schermen.js:1321-1322`, `sales/schermen.js:1334-1352`, `sales/schermen.js:1326-1330`).
  - Verstuurd volgt uit `mail_status`; zonder verstuurde mail heet een uitgegeven factuur Uitgegeven (`sales/schermen.js:1351-1352`).
  - Een factuur die met uitgegeven creditnota's tot nul of minder is teruggebracht, telt als gecrediteerd (`sales/schermen.js:1263-1271`, `sales/schermen.js:1349`).
  - De stand bij Exact per uitgegeven portaalfactuur: overgedragen als `factuur_exact` `geaccepteerd` is of `overdracht_status` overgedragen of geboekt, anders schaduw, mislukt, onbekend of wacht (`sales/schermen.js:1355-1358`).
  - Tab Open: blokken Te laat, Open, Concepten en Lijkt dubbel, met aantal en bedrag (`sales/schermen.js:1451-1458`, `sales/schermen.js:1497-1500`). Tab Alle facturen: geannuleerd alleen met het vinkje (`sales/schermen.js:1374-1376`, `sales/schermen.js:1553`).
  - Kaarten en grafiek rekenen alleen in euro en inclusief btw (`sales/schermen.js:1319`, `sales/schermen.js:1368`, `sales/schermen.js:1486-1487`).
  - Een klik op een maand in de grafiek kiest die maand in Alle facturen (`sales/schermen.js:1471`).
  - De kleur bij te laat komt uit `dztKleur` van de schil, anders rood (`sales/schermen.js:1331-1332`).
  - De exportlinks: vorige maand en het gekozen jaar (`sales/schermen.js:1556-1559`).
- **Gegevens:** via de routes.
- **Toets:** `sales/toets.mjs` (de pure regels van het scherm; CLAUDE.md:297 noemt `fxRij`, `fxMaanden`, `fxFilter`) `[alleen documentatie]` voor wat de toets precies dekt.
- **Zekerheid:** `[gecontroleerd]` voor het scherm.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonFacturen` | `sales/schermen.js:1477` |
| `fxRij`, `fxFilter`, `fxBlokken`, `fxGrafiek` | `sales/schermen.js:1334`, `sales/schermen.js:1374`, `sales/schermen.js:1452`, `sales/schermen.js:1459` |
| Doorsturen naar het portaal | `app.js:129` |
