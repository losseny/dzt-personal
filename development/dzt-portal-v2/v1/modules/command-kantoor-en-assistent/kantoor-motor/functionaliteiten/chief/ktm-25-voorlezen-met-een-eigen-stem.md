# KTM-25 Voorlezen met een eigen stem

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bericht of de opener wordt voorgelezen met een Nederlandse stem die op de eigen server draait, in delen van hele zinnen.
- **Stand in v1:** aan als het pakket `sherpa-onnx-node` en het stemmodel op de server staan; anders 503 en de server start gewoon (`kantoor/stem.mjs:5-6`, `kantoor/stem.mjs:53-61`, `kantoor/routes.mjs:357-360`). Of ze in productie staan: `[onbekend]`.
- **Wie:** de eigenaar.
- **Schermen:** de luidspreker bij een bericht (`kantoorVoorlees`, `app.js:10284`; `serverStem`, `app.js:10243-10260`); valt de server weg, dan een stem van het toestel (`toestelStem`, `app.js:10262`).
- **Routes, functie of taak:** `GET /api/kantoor?stem=<bericht-id|opener>&deel=<n>` (`kantoor/routes.mjs:343-362`); `delen` en `stemWav` (`kantoor/stem.mjs:37-47`, `kantoor/stem.mjs:66-82`).
- **Regels:** de tekst komt uit `kantoor_bericht`, de opener of de zin van een rij op Open, nooit uit het adres (`kantoor/routes.mjs:341-353`). De eerste zin los, de rest samen tot 220 tekens; markdown en emoji eruit (`kantoor/stem.mjs:19`, `kantoor/stem.mjs:37-47`). Het aantal delen staat in de kop `x-stem-delen` (`kantoor/routes.mjs:361`). Eén stuk tegelijk voor de hele server; de wav blijft in een cache per sha256 van stem en tekst (`kantoor/stem.mjs:49`, `kantoor/stem.mjs:63-82`). De map komt uit `DZT_STEMMEN`, anders een vaste map (`kantoor/stem.mjs:14`). De cache wordt nooit opgeruimd (`kantoor/stem.mjs:83`). In het log alleen een code (`kantoor/routes.mjs:358`).
- **Gegevens:** leest `kantoor_bericht`; bestanden in de stemmap.
- **Toets:** `kantoor/toets-stem.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `?stem`, `delen`, `schoon`, `stemWav`, `laad`, `serverStem` | `kantoor/routes.mjs:343`, `kantoor/stem.mjs:37`, `kantoor/stem.mjs:19`, `kantoor/stem.mjs:66`, `kantoor/stem.mjs:53`, `app.js:10243` |
