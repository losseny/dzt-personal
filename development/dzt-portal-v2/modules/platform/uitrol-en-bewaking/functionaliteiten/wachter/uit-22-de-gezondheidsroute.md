# UIT-22 De gezondheidsroute

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `GET /api/health` zegt of de server en de database antwoorden. Het antwoord is `{ ok: true }` met 200 of `{ ok: false }` met 503.
- **Stand in v1:** aan.
- **Wie:** iedereen die het adres kan bereiken; de route staat voor de identiteit (`server.mjs:1303-1308`). Op welke hosts hij van buitenaf bereikbaar is, bepalen de sloten per host in `server.mjs` (module server); de toets `urenmcp/toets.mjs:69` verwacht 404 op de host van de Team-MCP.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `GET /api/health` (`server.mjs:1305-1308`).
- **Regels:**
  - De route doet `SELECT 1` op de database; geen antwoord binnen 3000 ms telt als niet ok (`server.mjs:1306`).
  - Het antwoord bevat alleen de sleutel `ok`: geen gegevens, geen versie (`server.mjs:1303`, `server.mjs:1307`).
  - Gebruikers van de route: `herstart.mjs:26`, `herstart.mjs:82`, `uitrol.mjs:116`, `wachter.mjs:306`, `.github/workflows/portaal-bereikbaar.yml:17`.
- **Gegevens:** geen tabellen (alleen `SELECT 1`).
- **Toets:** `toets.mjs:227-228` (zonder identiteit, zonder gegevens).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `/api/health` | `server.mjs:1305` |
