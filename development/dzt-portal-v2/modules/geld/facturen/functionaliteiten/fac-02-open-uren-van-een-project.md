# FAC-02 Open uren van een project

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de losse factureerbare uurregels van één project tot en met een datum, met datum, duur, tarief, taak, notitie en medewerker.
- **Stand in v1:** aan (`facturen.mjs:253-258`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:254`).
- **Schermen:** geen scherm gevonden dat deze route aanroept in `sales/schermen.js` of `app.js` (gezocht op `api/factureerbaar`); wel gebruikt in de toetsen (`toets.mjs:635`, `toets.mjs:884`).
- **Routes, functie of taak:** `GET /api/factureerbaar/:id` (`facturen.mjs:253`), met `openUren` (`facturen.mjs:168-181`).
- **Regels:** dezelfde selectie als FAC-01, alleen uren (geen ritten of bonnen); `tot` standaard vandaag in Amsterdam (`facturen.mjs:255-257`).
- **Gegevens:** leest `uur`, `project`, `klant`, `taak`, `gebruiker`, `factuur_regel`, `care_contract`.
- **Toets:** `toets.mjs:635` (een weggehaalde regel is weer open).
- **Zekerheid:** `[gecontroleerd]`; of een ander scherm of een script de route gebruikt, is buiten de gezochte bestanden `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/factureerbaar/:id'` | `facturen.mjs:253` |
