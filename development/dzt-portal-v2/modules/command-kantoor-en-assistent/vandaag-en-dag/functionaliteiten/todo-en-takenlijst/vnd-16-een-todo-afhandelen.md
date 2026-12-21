# VND-16 Een todo afhandelen: Klaar, Niet nodig, terug en ongedaan

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klik van de eigenaar gaat een todo naar Done (Klaar) of Archived (Niet nodig), of terug naar een open stand. Ongedaan archiveert een todo die het gesprek maakte.
- **Stand in v1:** aan (`vandaag/todo.mjs:182-201`).
- **Wie:** alleen de eigenaar (`vandaag/todo.mjs:117`).
- **Schermen:** de veeg op Open (`app.js:7824`, `app.js:8009-8011`); het blok todo's (`app.js:4041`); de Home van het portaal (`portaal/portaal.js:1129`); de takenlijst ([VND-20](vnd-20-een-regel-afvinken.md)); MCP `todo_ongedaan` en `todo_status` (`mcp-tools.mjs:304-315`).
- **Routes, functie of taak:** `POST /api/todo` met `actie` `klaar`, `weg`, `terug` (met `naar`) of `ongedaan` (`vandaag/todo.mjs:116`, `vandaag/todo.mjs:182-201`).
- **Regels:**
  - Vlak voor het schrijven vers gelezen; alleen een pagina uit de to-do-lijst, niet in de prullenbak, niet privé of gevoelig (`vandaag/todo.mjs:187-190`).
  - Klaar en weg alleen vanaf een open stand; terug alleen vanaf Done of Archived naar Today, Inbox, ThisWeek, Waiting of Snoozed (`vandaag/todo.mjs:19`, `vandaag/todo.mjs:185-194`).
  - Ongedaan alleen als Notes `gesprek:<uuid>` is (`vandaag/todo.mjs:192`).
  - Alleen het veld Status; daarna teruglezen; wijkt het af, dan 502 (`vandaag/todo.mjs:195-200`).
  - Audit `todo.klaar`, `todo.weg`, `todo.terug` of `todo.ongedaan` met van, naar en teruggelezen (`vandaag/todo.mjs:199`).
  - Na het schrijven is de lijst vers (`vandaag/todo.mjs:197`).
- **Gegevens:** de to-do-lijst via `notion` (`[onbekend]` welke opslag); `audit_event`.
- **Toets:** `vandaag/toets.mjs` `[onbekend]` welk blok de POST dekt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Klaar, weg, terug, ongedaan in `POST /api/todo` | `vandaag/todo.mjs:182-201` |
