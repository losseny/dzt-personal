# VND-18 Een todo plannen: stand, datum en bij aankomst

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het woord van de eigenaar een andere open stand, een datum of de herinnering bij aankomst op kantoor zetten of weghalen.
- **Stand in v1:** aan (`vandaag/todo.mjs:156-181`).
- **Wie:** alleen de eigenaar.
- **Schermen:** de knop Bij aankomst in het blok todo's (`app.js:4048`); MCP `todo_status` (`mcp-tools.mjs:309-315`).
- **Routes, functie of taak:** `POST /api/todo` met `actie: 'zet'` (`vandaag/todo.mjs:159`).
- **Regels:**
  - Minstens een stand, een datum of bij aankomst (`vandaag/todo.mjs:162`).
  - De stand moet open zijn (Today, Inbox, ThisWeek, Waiting, Snoozed); een dichte todo alleen terug met een stand (`vandaag/todo.mjs:164`, `vandaag/todo.mjs:170`).
  - De datum vandaag tot een jaar vooruit, of `null` (`vandaag/todo.mjs:165`).
  - Alleen Status, Due Date en Bij aankomst; teruglezen; wijkt het af, dan 502 (`vandaag/todo.mjs:171-179`).
  - Audit `todo.zet` (`vandaag/todo.mjs:178`).
- **Gegevens:** de to-do-lijst via `notion` (`[onbekend]`); `audit_event`.
- **Toets:** geen toets gevonden in de gelezen blokkoppen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Actie `zet` | `vandaag/todo.mjs:156-181` |
