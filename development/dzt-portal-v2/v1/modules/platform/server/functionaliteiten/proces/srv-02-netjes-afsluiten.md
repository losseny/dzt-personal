# SRV-02 Netjes afsluiten

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een stopsein neemt de server geen nieuwe verzoeken meer aan, laat lopende mutaties uitlopen, bewaart de stand van de achtergrondtaken en sluit de pool.
- **Stand in v1:** aan, alleen in het opstartblok (`server.mjs:1777-1791`).
- **Wie:** het proces zelf.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de functie `stop` (`server.mjs:1781-1790`), gekoppeld aan `SIGTERM`, `SIGINT` en `SIGBREAK` (`server.mjs:1791`).
- **Regels:**
  - Een tweede sein stopt meteen met code 1 (`server.mjs:1782`).
  - `app.close()` en `app.closeIdleConnections()` (`server.mjs:1785`).
  - Wacht in stappen van 100 ms, hooguit 100 keer, zolang `app.mutatiesBezig()` niet nul is (`server.mjs:1786`, `server.mjs:1675`).
  - `achtergrond.bewaar()`; een fout daarin wordt genegeerd (`server.mjs:1787`).
  - `db.end()` met een grens van 5000 ms (`server.mjs:1788`).
  - Het commentaar zegt dat de Windows-taak en `herstart.mjs` het proces doden zonder sein, zodat dit daar niet loopt (`server.mjs:1778-1779`).
- **Gegevens:** geen eigen tabellen; `achtergrond.bewaar` hoort bij module achtergrond-en-ai.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de code; of dit pad in productie ooit loopt is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stop` | `server.mjs:1781` |
| `server.mutatiesBezig` | `server.mjs:1675` |
