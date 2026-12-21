# VND-39 Volg mijn rit

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zolang de app open is en de eigenaar zijn rit laat volgen, rekent de server de resterende rijtijd naar de eerste zakelijke afspraak met een plek vandaag. De positie wordt nooit bewaard.
- **Stand in v1:** aan (`dag/routes.mjs:991-1017`).
- **Wie:** alleen de eigenaar.
- **Schermen:** de autostand en het startscherm (`app.js:7017`, `app.js:7057`).
- **Routes, functie of taak:** `POST /api/onderweg { lat, lng, van }` (`dag/routes.mjs:998`).
- **Regels:**
  - `lat` en `lng` geldig, anders 400 (`dag/routes.mjs:1000-1001`).
  - Alleen naar het doel uit de laatste `/api/dag` met hetzelfde begin; anders `{ fout: 'geen_doel' }` (`dag/routes.mjs:1003-1004`, `dag/routes.mjs:1134-1135`).
  - Hooguit één meting per `LIVE_MS` = 55 s; daartussen het vorige antwoord (`dag/routes.mjs:62`, `dag/routes.mjs:1006`).
  - Hetzelfde dagbudget tot de reserve van de vertrekmelding (`dag/routes.mjs:1008`).
  - Geen bon en geen audit (`ZONDER_BON`, `server.mjs:1116`); Open wordt er niet oud van (`server.mjs:1637`).
  - Het antwoord: minuten, aankomst en het begin; nooit een positie (`dag/routes.mjs:1005`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1452` (de autostand) `[onbekend]` of de route zelf gedekt is.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/onderweg`, `ritDoel`, `laatsteEta` | `dag/routes.mjs:998`, `dag/routes.mjs:356` |
