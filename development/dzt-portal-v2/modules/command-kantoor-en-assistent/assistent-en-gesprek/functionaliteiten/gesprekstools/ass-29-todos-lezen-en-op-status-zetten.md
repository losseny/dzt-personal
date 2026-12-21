# ASS-29 Todo's lezen en op status zetten

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de open todo's of de todo's die sinds een datum klaar zijn. Hij zet de status, de datum of de herinnering bij aankomst van een todo, alleen als de eigenaar dat in het gesprek zegt.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`server.mjs:380`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `todo_lezen` (`mcp-tools.mjs:212-216`; `GET /api/todo`, met `stand=klaar&sinds=`) en `todo_status` (`mcp-tools.mjs:309-323`; `POST /api/todo`).
- **Regels:**
  - `todo_lezen` met `klaar` zonder `sinds`: de laatste zeven dagen (`mcp-tools.mjs:216`).
  - `todo_status`: Done en Archived gaan als `klaar` en `weg`; een open stand (Today, Inbox, ThisWeek, Waiting, Snoozed) als `zet` met `naar` (`mcp-tools.mjs:63-64`, `mcp-tools.mjs:319-322`).
  - Zonder status, datum of herinnering een fout; Done of Archived samen met een datum of herinnering een fout (`mcp-tools.mjs:317`, `mcp-tools.mjs:320`).
  - Een datum moet bestaan (`isDatum`), `null` haalt hem weg (`mcp-tools.mjs:61`, `mcp-tools.mjs:314`).
- **Gegevens:** via de todo-route van Vandaag en dag.
- **Toets:** `scherm/toets.mjs:301` (guard, `todo_status`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `todo_lezen`, `todo_status`, `STATUS` | `mcp-tools.mjs:212`, `mcp-tools.mjs:309`, `mcp-tools.mjs:63` |
