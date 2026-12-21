# ASS-28 Een todo maken of ongedaan maken

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt een todo in Kleine to-do's op wat de eigenaar in het gesprek zegt, met titel, volgende stap en eventueel klant, mailgesprek, prioriteit, domein, datum, status en herinnering bij aankomst op kantoor. Een todo die het gesprek maakte kan Claude ongedaan maken (Archived).
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account (`POST /api/todo` in `AGENT_ROUTES`, `server.mjs:380`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `todo_maken` (`mcp-tools.mjs:192-210`; `POST /api/todo` met `actie: 'gesprek'`) en `todo_ongedaan` (`mcp-tools.mjs:304-307`; `POST /api/todo` met `actie: 'ongedaan'`).
- **Regels:**
  - Titel 3 tot 200 tekens, volgende stap 3 tot 500; status alleen Today, Inbox of ThisWeek (`mcp-tools.mjs:198-202`).
  - Een mailgesprek als uuid van DZT Mail wordt eerst via `GET /api/project` vertaald naar het Gmail-gesprek; niet gevonden geeft een fout zonder todo (`mcp-tools.mjs:204-205`).
  - De todo krijgt de markering `gesprek:<opdracht_id of nieuwe uuid>` (`mcp-tools.mjs:208`); het antwoord zegt of hij al bestond (`mcp-tools.mjs:209`). Het zoeken naar een bestaande todo doet de server (`mcp-tools.mjs:194`).
  - `todo_ongedaan` alleen voor een todo die het gesprek maakte; dat keurt de server (`mcp-tools.mjs:305`).
- **Gegevens:** via de todo-route van Vandaag en dag.
- **Toets:** `scherm/toets.mjs:79` (de todo-schrijver: eerst zoeken, dan maken, dan teruglezen), `scherm/toets.mjs:301`.
- **Zekerheid:** `[gecontroleerd]` voor de tool; de opslag hoort bij de todo-route.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `todo_maken`, `todo_ongedaan` | `mcp-tools.mjs:192`, `mcp-tools.mjs:304` |
