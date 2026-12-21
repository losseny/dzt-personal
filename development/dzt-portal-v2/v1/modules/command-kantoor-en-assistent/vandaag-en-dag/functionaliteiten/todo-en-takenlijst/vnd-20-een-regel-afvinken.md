# VND-20 Een regel van de takenlijst afvinken

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één regel op klaar: een ticket of dev-item klaar, een projecttaak klaar, een to-do op Done. Bij een ticket eerst wat er gedaan is.
- **Stand in v1:** aan (`vandaag/takenlijst.mjs:64-86`).
- **Wie:** zoals [VND-19](vnd-19-de-takenlijst-lezen.md); daarna de rechten van de route van dat soort werk (`vandaag/takenlijst.mjs:7-8`).
- **Schermen:** de knop Klaar op `/tekst` (`vandaag/tekst.js:28-38`); MCP `takenlijst_afvinken` (`urenmcp/mcp.mjs:1131-1135`).
- **Routes, functie of taak:** `POST /api/takenlijst` met `{ actie: 'klaar', ref, gedaan? }` (`vandaag/takenlijst.mjs:64`).
- **Regels:**
  - Alleen een ref van hooguit 60 tekens die nu op de eigen lijst staat, anders 404 (`vandaag/takenlijst.mjs:66-68`).
  - To-do via `POST /api/todo` (klaar); projecttaak via `PUT /api/projectstappen/:id` met `row_version`; ticket of dev-item via `PUT /api/werk/:id` met `row_version` (`vandaag/takenlijst.mjs:69-84`).
  - Met `gedaan` (hooguit 2000 tekens) eerst een opmerking `Gedaan: …` op het ticket (`vandaag/takenlijst.mjs:77-82`).
- **Gegevens:** leest `projectstap`, `werkitem`; schrijft via de routes van Werk en todo.
- **Toets:** geen toets van de POST gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/takenlijst` | `vandaag/takenlijst.mjs:64-86` |
