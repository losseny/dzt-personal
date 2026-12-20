# RIT-04 Een rit weghalen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker haalt zijn eigen rit weg zolang de week open is.
- **Stand in v1:** aan; geen flag in de route (`ritten.mjs:246-251`).
- **Wie:** alleen de eigenaar van de rit met `rit.eigen` (`ritten.mjs:171-176`).
- **Schermen:** Command, de knop Weghalen in het ritvenster (`app.js:1879-1881`). De Uren-app haalt een rit weg met het stuk (module Uren, URN-29).
- **Routes, functie of taak:** `DELETE /api/ritten/:id` (`ritten.mjs:246`).
- **Regels:**
  - Week open, rij vergrendeld (`ritten.mjs:172-174`).
  - Geen controle op `row_version` (`ritten.mjs:246-251`).
  - Gekoppelde parkeerbonnen blijven bestaan; hun `rit_id` wordt leeg door de database (`migraties/028-rit-parkeerbon.sql:4`).
  - Audit `rit.verwijderd` (`ritten.mjs:249`).
- **Gegevens:** schrijft `rit`; via de database `declaratie.rit_id`.
- **Toets:** `toets.mjs:2088` (ingediende week: niet weghalen); `toets.mjs:1999` (weghalen na de betaalwijzen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/ritten/:id'`, `wijzigbaar` | `ritten.mjs:246`, `ritten.mjs:171` |
