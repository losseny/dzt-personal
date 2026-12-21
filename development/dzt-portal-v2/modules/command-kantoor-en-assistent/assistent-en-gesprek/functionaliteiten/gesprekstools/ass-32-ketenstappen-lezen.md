# ASS-32 Ketenstappen lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de afgevinkte stappen van de zakelijke ketens sinds een datum.
- **Stand in v1:** geregistreerd lokaal en op afstand (`mcp-tools.mjs:60`); `/api/ketens` staat niet in `AGENT_ROUTES` (`server.mjs:380-388`), op afstand dus 404. `[gecontroleerd]`.
- **Wie:** de eigenaar lokaal.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tool `ketenstappen_lezen` (`mcp-tools.mjs:276-279`; `GET /api/ketens?stand=klaar&sinds=`).
- **Regels:** `sinds` is verplicht als JJJJ-MM-DD (`mcp-tools.mjs:278`).
- **Gegevens:** via de route van Regels en ketens.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ketenstappen_lezen` | `mcp-tools.mjs:276` |
