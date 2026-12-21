# CAR-05 Een Care-contract wijzigen of beëindigen

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zolang er niets gefactureerd is, kan elk veld van het contract wijzigen behalve het project. Daarna kan het contract alleen een einddatum krijgen; de velden van de Care-reis kunnen altijd wijzigen.
- **Stand in v1:** aan (`care.mjs:168-196`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`care.mjs:171`).
- **Schermen:** Facturen, Care-contracten, knop Wijzigen of Beëindigen (`sales/schermen.js:1848`); het venster zet bij een gefactureerd contract project, omschrijving, periode, bedrag, uren en start op alleen lezen (`sales/schermen.js:1859-1864`).
- **Routes, functie of taak:** `PUT /api/care/:id` (`care.mjs:169`).
- **Regels:** `row_version` moet gelijk zijn, anders 409 (`care.mjs:173`). De velden van de reis worden eerst gekeurd en gezet (`care.mjs:174-176`). Is er al een niet-vrije factuurregel: alleen reisvelden geeft alleen een hogere `row_version` (`care.mjs:178-179`); anders mag alleen `tot`, een datum op of na `van`, niet vóór de laatst gefactureerde periode en zonder overlap (`care.mjs:180-186`). Zonder factuur wordt alles opnieuw gekeurd met `invoer` en op overlap (`care.mjs:187-189`); `factuur_klant_id` wordt in deze route niet bijgewerkt (`care.mjs:190-192`). Audit `care.gewijzigd` met de namen van de velden (`care.mjs:194`).
- **Gegevens:** schrijft `care_contract`; leest `factuur_regel`, `gebruiker`, `rol_permissie`.
- **Toets:** `toets.mjs:861-864` (bedrag na factuur 409, einde vóór gefactureerde periode 409, einde erna 200); `care/toets.mjs:167`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/care/:id'`, `contract` | `care.mjs:169`, `care.mjs:73` |
