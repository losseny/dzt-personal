# GEH-28 De sleutel van Google Routes vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt de API-sleutel van Google Routes voor de kilometers, rekent een proefroute en bewaart de sleutel als die slaagt.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:routes` (`package.json:31`), het script `sleutel-routes.mjs`.
- **Regels:** De invoer die verborgen moet blijven wordt niet op het scherm herhaald: het script vervangt `_writeToOutput` van `readline` zodat alleen de vraag verschijnt (`sleutel-routes.mjs:11`). De sleutel moet passen op `^AIza[0-9A-Za-z_-]{35}$`; anders niets bewaard (`sleutel-routes.mjs:18`). Het script rekent met `echteRoute` uit `vertrekadres.mjs` een vaste proefroute tussen twee stations (`sleutel-routes.mjs:19`). Zonder meters in het antwoord: niets bewaard (`sleutel-routes.mjs:20`). Het toont de afstand in kilometers (`sleutel-routes.mjs:21`). Bewaard onder `ROUTES_GEHEIM` (`sleutel-routes.mjs:22`).
- **Gegevens:** schrijft het geheim `routes-api` (`vertrekadres.mjs:16`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-routes.mjs:16` |
| `ROUTES_GEHEIM`, `echteRoute` | `vertrekadres.mjs:16`; `echteRoute` niet gelezen |
