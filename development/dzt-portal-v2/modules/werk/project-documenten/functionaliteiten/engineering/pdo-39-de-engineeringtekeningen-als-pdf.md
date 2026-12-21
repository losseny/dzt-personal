# PDO-39 De engineeringtekeningen als PDF

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een PDF met het rackschema en de single line per rack, op A3 liggend, gemaakt uit de stand van nu en nooit bewaard.
- **Stand in v1:** aan (`werk/projectdoc.mjs:756-768`). `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:758`, `server.mjs:343`).
- **Schermen:** Werk `#doc/<project>/engineering`, knop "Tekeningen (PDF)" als er kabels zijn (`werk/scherm.js:2748`).
- **Routes, functie of taak:** `GET /api/projectdocschema/:id` (`werk/projectdoc.mjs:757`); `engineeringHtml` (`werk/engineering.mjs:427`) en `maakPdf` (`werk/projectdoc.mjs:12`).
- **Regels:** 404 als er geen kabel aan een rack is (`werk/projectdoc.mjs:762`). De voet noemt de bron en de datum van de laatste wijziging aan een kabel (`werk/projectdoc.mjs:764-767`).
- **Gegevens:** leest `projectdoc_kabel`, `projectdoc_engineering`, `projectdoc`, `project`, `klant`.
- **Toets:** `werk/toets-projectdoc.mjs:134`.
- **Zekerheid:** `[gecontroleerd]` voor de route; `engineeringHtml` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectdocschema/:id'`, `engineeringHtml` | `werk/projectdoc.mjs:757`, `werk/engineering.mjs:427` |
