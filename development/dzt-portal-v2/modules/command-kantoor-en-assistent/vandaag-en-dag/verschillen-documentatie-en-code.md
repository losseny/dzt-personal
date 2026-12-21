# Vandaag en dag: verschillen tussen documentatie en code

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:882` (Vandaag-dashboard): de todo's "hooguit 12" | Geen kap: alle open todo's, doorgelezen tot 10 pagina's van 100 (`vandaag/todo.mjs:8-9`, `vandaag/todo.mjs:67-75`) |
| `CLAUDE.md:1000` (Je dag): Misschien vergeten "hooguit 3" | `MAX_VERGETEN` = 6 (`vandaag/dag.mjs:20`; het commentaar `vandaag/dag.mjs:7` zegt ook 6) |
| Commentaar `dag/routes.mjs:13`: Google Routes "Hooguit 40 per dag" | `MAX_VERKEER_PER_DAG` = 200 (`dag/routes.mjs:58`) |
| `CLAUDE.md:903` (Vandaag als assistent) en de toetskop `vandaag/toets.mjs:394`: toewijzen aan twee met naam genoemde collega's | Doorzetten accepteert elke collega in `COLLEGAS` uit `kantoor/linear.mjs`; de foutmelding noemt drie collega's (`vandaag/doorzet.mjs:7`, `vandaag/doorzet.mjs:101`) |
| `app.js:382` en `app.js:3631-3633`: Je dag (`#dagbeeld`) verdwijnt op 19 december | Op het meetpunt (20 december 2026) staat `toonDagbeeld` nog in de code; op het portaal stuurt `portaalPlek` het adres naar `/` (`app.js:3628`, `app.js:117`) |
| Commentaar `vandaag/moment.mjs:5`: de lijst van momenten | Mist `meeting`, dat `kiesMoment` wel teruggeeft (`vandaag/moment.mjs:242`) |
| Beschrijving van `todo_maken`: todo's staan "in DZT, sinds 18 nov 2026 niet meer in Notion" (`mcp-tools.mjs:193`) | `vandaag/todo.mjs` praat met een Notion-vorm (`/v1/data_sources/…/query`, `/v1/pages/…`) via de functie `notion` uit `maakTodoNotion` (`vandaag/todo.mjs:69`, `vandaag/todo.mjs:166`, `server.mjs:1721`); welke opslag erachter zit, is niet gelezen `[onbekend]` |
| `CLAUDE.md:879-882`: Vandaag leest de agenda en de nieuwste mail los per blok | Het scherm `toonVandaag` wordt niet meer getoond (`app.js:366-367`); Open leest de bronnen op de server (`vandaag/open.mjs:521-554`). `CLAUDE.md:891-893` zegt dat zelf ook |
| Commentaar `vandaag/open.mjs:5`: "Alleen de eigenaar" | Klopt, maar de route geeft 403 waar de andere routes van de module 404 geven (`vandaag/open.mjs:640`, `dag/routes.mjs:477`) |

Niet als verschil gevonden in de gelezen secties: de bundels (`CLAUDE.md:1257-1275`), de vertrekmelding (`CLAUDE.md:1392-1400`), de denktank (`CLAUDE.md:1186-1192`) en Open (`CLAUDE.md:933-960`) komen op de gelezen punten overeen met de code.
