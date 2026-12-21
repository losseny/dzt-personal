# PRJ-14 Een fase wijzigen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naam, doel en streefdatum van een fase wijzigen, zolang hij niet af is.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:618`).
- **Wie:** `werk.gebruiken`. Via Claude zet `project_bijwerken` de streefdatum van een fase (`urenmcp/mcp.mjs:733`).
- **Schermen:** Werk, projectpagina, knop Fase wijzigen bij een fase die niet af is (`werk/scherm.js:2171`, `faseBlad`, `werk/scherm.js:2094-2096`).
- **Routes, functie of taak:** `PUT /api/projectfases/:id` (`werk/projecten.mjs:617-631`).
- **Regels:** `row_version` van de fase moet kloppen; het project is niet afgerond (`fase`, `werk/projecten.mjs:265-271`); een fase die af is eerst terugzetten (`werk/projecten.mjs:620`). Naam 2 tot 80, doel hooguit 500, streefdatum een datum of leeg (`werk/projecten.mjs:622-624`). Het project krijgt een nieuwe `row_version` (`werk/projecten.mjs:628`, `werk/projecten.mjs:272`). Audit `projectfase.gewijzigd` (`werk/projecten.mjs:629`).
- **Gegevens:** schrijft `projectfase`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:443`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectfases/:id'`, `fase`, `projectBij` | `werk/projecten.mjs:617`, `werk/projecten.mjs:265`, `werk/projecten.mjs:272` |
