# MKT-20 Toegang tot de Content Hub

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bepaalt wie de Content Hub ziet: alleen de eigenaar en alleen zijn eigen video's. Voor iedereen anders geeft elke route 404.
- **Stand in v1:** achter de flag `content` (beginwaarde true, `migraties/1141-content.sql:26-28`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`isFitEigenaar`, `fit/routes.mjs:17`), niet het agent-account (`content/routes.mjs:38-40`).
- **Schermen:** `/content`, `/content.js`, `/content.webmanifest` (`server.mjs:1230-1231`); in Command de ingang Content in de lijst van modules (`app.js:563`). Bij 404 toont het scherm dat Content niet aanstaat (`content/scherm.js:68`).
- **Routes, functie of taak:** `poort` (`content/routes.mjs:38-40`) in elke route en in de ruwe kant (`content/routes.mjs:142`); `item` leest alleen rijen met `gebruiker_id` van de aanvrager (`content/routes.mjs:41-45`). `GET /api/ik` geeft `content: true` (`server.mjs:661`).
- **Regels:** de paden `/api/content`, `/api/contentdeel` en `/api/contentvideo` staan in `AGENT_NOOIT` (`server.mjs:392`). `/content` staat niet in `PORTAAL_SCHIL` (`server.mjs:268`); op het portaal-adres komt alleen de eigenaar erbij via de algemene regel voor de eigenaar (`server.mjs:1550`).
- **Gegevens:** leest `content_item`, `feature_flag`.
- **Toets:** `content/toets.mjs:113` (een ander krijgt 404), `content/toets.mjs:206` (de schakelaar uit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakContent`, `poort`, `item`, `VLAG` | `content/routes.mjs:37`, `content/routes.mjs:38`, `content/routes.mjs:41`, `content/routes.mjs:22` |
| `AGENT_NOOIT` | `server.mjs:392` |
