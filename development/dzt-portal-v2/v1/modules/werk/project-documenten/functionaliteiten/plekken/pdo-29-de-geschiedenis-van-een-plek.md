# PDO-29 De geschiedenis van een plek

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per plek zien wat er stond, wie het veranderde en wanneer.
- **Stand in v1:** achter de vlag `projectdoc.punten` (begint uit) (`werk/projectdoc.mjs:225-228`). `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:226`, `server.mjs:343`).
- **Schermen:** Werk, formulier `puntBlad`, inklapblok Geschiedenis (`werk/scherm.js:2573`, `werk/scherm.js:2547-2560`).
- **Routes, functie of taak:** `GET /api/projectdocpunt/:id/geschiedenis` (`werk/projectdoc.mjs:225`).
- **Regels:** de laatste 100 wijzigingen met de naam van wie (`werk/projectdoc.mjs:183-184`).
- **Gegevens:** leest `projectdoc_versie`, `gebruiker`.
- **Toets:** `werk/toets-projectdoc.mjs:588`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectdocpunt/:id/geschiedenis'`, `geschiedenis` | `werk/projectdoc.mjs:225`, `werk/projectdoc.mjs:183` |
