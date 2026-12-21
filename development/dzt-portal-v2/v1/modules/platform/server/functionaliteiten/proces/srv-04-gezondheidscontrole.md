# SRV-04 Gezondheidscontrole

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een adres dat zegt of de server en de database antwoorden, zonder identiteit en zonder gegevens.
- **Stand in v1:** aan.
- **Wie:** iedereen die de server kan bereiken; er is geen aanmelding nodig (`server.mjs:1303-1308`).
- **Schermen:** geen scherm. De wachter gebruikt het (`wachter.mjs:306`, module uitrol-en-bewaking).
- **Routes, functie of taak:** `GET /api/health`, buiten de routetabel (`server.mjs:1305-1308`).
- **Regels:**
  - Voert `SELECT 1` uit; geen antwoord binnen 3000 ms telt als niet goed (`server.mjs:1306`).
  - Antwoord `{ ok: true }` met 200 of `{ ok: false }` met 503 (`server.mjs:1307`).
  - Op de hosts van de team-MCP bestaat dit adres niet: die controle staat ervoor (`server.mjs:1293-1302`).
- **Gegevens:** geen tabellen.
- **Toets:** `toets.mjs:227-228`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Health-controle | `server.mjs:1305` |
