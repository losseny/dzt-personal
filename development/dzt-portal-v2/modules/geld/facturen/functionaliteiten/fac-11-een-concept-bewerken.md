# FAC-11 Een concept bewerken

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in een conceptfactuur de omschrijving, de referentie van de klant en de btw-behandeling aanpassen, regels weghalen (de uren komen weer vrij), uren afboeken (minder minuten met een reden), een vrije regel of termijnregel aanpassen en een vrije regel toevoegen.
- **Stand in v1:** aan (`facturen.mjs:399-439`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:401`).
- **Schermen:** `toonFactuur`: velden Omschrijving, Uw referentie en Btw met de knop Opslaan; per uurregel een veld met uren (afboeken vraagt een reden); per vrije regel velden voor omschrijving en bedrag die bij verlaten opslaan; per regel de knop weghalen; onderaan een nieuwe regel met + Regel (`sales/schermen.js:1918-1949`, `sales/schermen.js:1955`, `sales/schermen.js:1998-2003`). Elke wijziging stuurt de bekende `row_version` mee (`sales/schermen.js:1922`).
- **Routes, functie of taak:** `PUT /api/facturen/:id` met `row_version`, `omschrijving`, `referentie`, `btw_behandeling`, `verwijder`, `afboeken`, `wijzig` en `nieuw` (`facturen.mjs:400`).
- **Regels:**
  - Alleen een concept (409) en alleen met dezelfde `row_version` als in de database, anders 409 "iemand anders heeft deze factuur intussen gewijzigd" (`facturen.mjs:402-406`).
  - Omschrijving hooguit 2000 tekens, referentie hooguit 200, btw-behandeling `nl`, `verlegd_eu` of `export` (`facturen.mjs:407-409`).
  - `verwijder`: de regel moet bij deze factuur horen, anders 404; met de regel vervalt de reservering (`facturen.mjs:410-413`).
  - `afboeken`: alleen een uurregel; minuten van 1 tot de geregistreerde duur; minder dan de duur vraagt een reden van hooguit 300 tekens; gelijk aan de duur wist de reden; het bedrag wordt opnieuw berekend (`facturen.mjs:414-423`).
  - `wijzig`: alleen een regel met bron `vrij` of `termijn`, anders 409; dezelfde keuring als een nieuwe vrije regel (`facturen.mjs:424-432`, `facturen.mjs:201-205`).
  - `nieuw`: vrije regels met `volgorde` 1000 (`facturen.mjs:433`).
  - De btw-behandeling zet ook het tarief in basispunten (`facturen.mjs:434-436`, `facturen.mjs:23`); `row_version` gaat een omhoog en komt terug (`facturen.mjs:435`, `facturen.mjs:438`).
  - Audit `factuur.gewijzigd` met de aantallen (`facturen.mjs:437`).
  - De database laat regels van een niet-concept niet wijzigen (`migraties/011-facturen.sql:87-97`).
- **Gegevens:** schrijft `factuur`, `factuur_regel`; leest `uur`.
- **Toets:** `toets.mjs:614` (een vrije regel aanpassen, een uurregel niet); `toets.mjs:635` (weggehaalde regel is weer open).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/facturen/:id'` | `facturen.mjs:400` |
| `regelRij`, `opslaan` | `sales/schermen.js:1923`, `sales/schermen.js:1922` |
