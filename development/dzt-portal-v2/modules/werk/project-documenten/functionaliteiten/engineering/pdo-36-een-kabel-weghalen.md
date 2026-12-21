# PDO-36 Een kabel weghalen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kabel uit de kabellijst halen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:671-684`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`werk/projectdoc.mjs:675`); de knop alleen met `mag_weg` (`werk/scherm.js:2836`).
- **Schermen:** Werk, formulier `kabelBlad`, knop Weghalen (`werk/scherm.js:2836-2838`).
- **Routes, functie of taak:** `DELETE /api/projectdockabel/:id?row_version=…` (`werk/projectdoc.mjs:672`).
- **Regels:** `row_version` in de query verplicht (400) en gelijk (409) (`werk/projectdoc.mjs:679-680`). Audit `projectdoc.kabelweg` met de oude stand (`werk/projectdoc.mjs:682`).
- **Gegevens:** schrijft `projectdoc_kabel`.
- **Toets:** `werk/toets-projectdoc.mjs:285`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/projectdockabel/:id'` | `werk/projectdoc.mjs:672` |
