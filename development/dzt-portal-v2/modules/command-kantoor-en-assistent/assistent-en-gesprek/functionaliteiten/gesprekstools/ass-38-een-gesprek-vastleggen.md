# ASS-38 Een gesprek vastleggen (leg_vast)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude legt aan het eind van een onderwerp een notitie vast met onderwerp, besluiten en vervolg (ASS-13).
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:380`).
- **Schermen:** Command blok `gesprek` (ASS-14).
- **Routes, functie of taak:** tool `leg_vast` (`mcp-tools.mjs:425-432`; `POST /api/gespreknotities`).
- **Regels:** de tool weigert privé al vóór de server met dezelfde `isPrive` (`mcp-tools.mjs:430`, `mcp-tools.mjs:16`); onderwerp 1 tot 200 tekens, besluiten en vervolg hooguit 20 regels van 1 tot 500 tekens (`mcp-tools.mjs:428`).
- **Gegevens:** zie ASS-13.
- **Toets:** `scherm/toets.mjs:150`, `scherm/toets.mjs:301`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leg_vast` | `mcp-tools.mjs:425` |
