# PRJ-03 Een projectkaart naar een andere kolom slepen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart naar een andere kolom slepen zet de fases af of open: de fases vóór de eerste fase die bij die kolom hoort gaan af, die fase en de rest gaan weer open.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken`; de greep ontbreekt voor een partner en op een afgerond project (`werk/scherm.js:1954`).
- **Schermen:** Werk, `#projecten`; slepen met muis of vinger aan de greep (`sleepbaar`, `werk/scherm.js:1762`, `werk/scherm.js:1971`); na het slepen een melding met Ongedaan (`werk/scherm.js:1944-1951`; zie PRJ-04).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/kolom` (`werk/projecten.mjs:749-768`).
- **Regels:**
  - `row_version` moet kloppen, anders 409 (`werk/projecten.mjs:259-264`); niet op een afgerond project (`werk/projecten.mjs:752`).
  - De kolom moet bestaan (`werk/projecten.mjs:753`); naar Nog geen plan kan niet (`werk/projecten.mjs:755`); zonder fases 409 (`werk/projecten.mjs:756`); geen fase voor die kolom 409, behalve Klaar voor service: dan gaan alle fases af (`werk/projecten.mjs:757-758`, `werk/projecten.mjs:761`).
  - De vorige stand van elke fase (`af_op`, `af_door`) gaat mee in de audit `project.kolom` met de nieuwe `row_version` (`werk/projecten.mjs:765-766`).
- **Gegevens:** schrijft `projectfase` (`af_op`, `af_door`), `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:1054`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/kolom'`, `vergrendel`, `kolomVan` | `werk/projecten.mjs:749`, `werk/projecten.mjs:259`, `werk/kern.mjs:209` |
| `naarKolom`, `sleepbaar` | `werk/scherm.js:1944`, `werk/scherm.js:1762` |
