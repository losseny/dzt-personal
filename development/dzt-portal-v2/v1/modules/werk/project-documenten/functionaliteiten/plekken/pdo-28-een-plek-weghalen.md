# PDO-28 Een plek weghalen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een plek uit de documentatie halen; de apparaten blijven staan zonder plek.
- **Stand in v1:** achter de vlag `projectdoc.punten` (begint uit) (`werk/projectdoc.mjs:214-223`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`werk/projectdoc.mjs:217`); de knop alleen met `cc.eigenaar` (`werk/scherm.js:2568`).
- **Schermen:** Werk, formulier `puntBlad`, knop Weghalen met bevestiging (`werk/scherm.js:2568-2571`).
- **Routes, functie of taak:** `DELETE /api/projectdocpunt/:id` (`werk/projectdoc.mjs:214`).
- **Regels:** geen `row_version` nodig. De oude stand gaat met `weg: true` in `projectdoc_versie` (`werk/projectdoc.mjs:218-220`). `projectdoc.punt_id` wordt leeg door `ON DELETE SET NULL` (`migraties/1420-projectdoc-punten.sql:21`). Audit `projectdoc.punt.weg` (`werk/projectdoc.mjs:221`).
- **Gegevens:** schrijft `projectdoc_punt`, `projectdoc_versie`; via de database `projectdoc`.
- **Toets:** `werk/toets-projectdoc.mjs:597`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/projectdocpunt/:id'` | `werk/projectdoc.mjs:214` |
