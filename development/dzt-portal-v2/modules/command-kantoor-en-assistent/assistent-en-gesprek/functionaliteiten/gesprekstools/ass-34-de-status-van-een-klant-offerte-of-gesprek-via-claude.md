# ASS-34 De status van een klant, offerte of gesprek via Claude (project_status)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest het overzicht van ASS-12 voor een klant, mailgesprek of offerte en geeft het kort terug.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:380`).
- **Schermen:** geen scherm; tonen met `scherm_toon` blok `project` (`mcp-tools.mjs:330`).
- **Routes, functie of taak:** tool `project_status` (`mcp-tools.mjs:325-335`) naar `GET /api/project` (`mcp-tools.mjs:76`).
- **Regels:** een van `klant`, `threadId` of `offerte` is nodig (`mcp-tools.mjs:333`); het antwoord is kort (`doeKort`, `mcp-tools.mjs:332`).
- **Gegevens:** zie ASS-12.
- **Toets:** `scherm/toets.mjs:301` (guard, `project_status`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `project_status`, `project` | `mcp-tools.mjs:325`, `mcp-tools.mjs:76` |
