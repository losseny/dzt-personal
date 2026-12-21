# ASS-37 Tips van de board en de stand van Learning lezen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de open tips van de Strategy board en de stand van de stagiairs in DZT Learning (voortgang, opdrachten, losse opdrachten).
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16) (`server.mjs:380`, `server.mjs:385`). Staat de schakelaar van die onderdelen uit, dan zegt de server onbekend (`mcp-tools.mjs:409`, `mcp-tools.mjs:421`). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account.
- **Schermen:** geen scherm; tonen met `scherm_toon` blok `tips` of `learning`.
- **Routes, functie of taak:** tools `board_tips` (`mcp-tools.mjs:406-414`; `GET /api/boardtips`) en `learning_status` (`mcp-tools.mjs:416-423`; `GET /api/learningstatus`, met `alleen=opdrachten`).
- **Regels:** alleen lezen; volgens de beschrijving staan reflectie-antwoorden en eigen vragen van een stagiair er nooit in (`mcp-tools.mjs:420`).
- **Gegevens:** via de routes van Kantoor en Learning.
- **Toets:** `scherm/toets.mjs:264` (board_tips leest alleen).
- **Zekerheid:** `[gecontroleerd]` voor de tools.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `board_tips`, `learning_status` | `mcp-tools.mjs:406`, `mcp-tools.mjs:416` |
