# FAC-18 Creditnota

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een uitgegeven factuur een concept-creditnota maken met een reden en de keuze of de uren opnieuw gefactureerd worden. De creditnota kopieert de regels van de PDF met een negatief bedrag. Pas bij het uitgeven van de creditnota komen bij "ja" de bronregels achter de gecrediteerde regels weer vrij.
- **Stand in v1:** aan (`facturen.mjs:557-576`, `facturen.mjs:539-546`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` voor het concept (`facturen.mjs:559`); `factuur.uitgeven` voor de uitgifte (`facturen.mjs:499`).
- **Schermen:** knop Creditnota op een uitgegeven factuur van soort factuur (`sales/schermen.js:1966`); het venster met reden en de keuze Ja of Nee (`sales/schermen.js:2024-2036`); op de creditnota de verwijzing en de keuze (`sales/schermen.js:1983`).
- **Routes, functie of taak:** `POST /api/facturen/:id/credit` (`facturen.mjs:558`); het vrijgeven in `POST /api/facturen/:id/uitgeven` (`facturen.mjs:542-546`).
- **Regels:**
  - `herfactureren` moet waar of onwaar zijn; een reden van hooguit 500 tekens is verplicht (`facturen.mjs:560-561`).
  - Alleen een uitgegeven factuur van soort factuur, anders 409 (`facturen.mjs:564`).
  - Per factuur hooguit één niet-geannuleerde creditnota, anders 409 (`facturen.mjs:565`).
  - Het concept krijgt klant, project, btw en referentie van het origineel en de omschrijving "Creditering van factuur <nummer>: <reden>" (`facturen.mjs:566-568`).
  - Elke weergaveregel uit de snapshot van het origineel wordt een vrije regel met een negatief bedrag; `volgorde` is de plek in de snapshot (`facturen.mjs:569-573`).
  - Bij uitgifte met herfactureren: van elke creditregel met `volgorde` onder 1000 worden de `regel_ids` uit de snapshot van het origineel opgezocht; alleen regels met een uur, rit, Care-contract of bon worden vrij (`facturen.mjs:539-546`). Een regel die later in het concept is toegevoegd (`volgorde` 1000) geeft niets vrij (`facturen.mjs:540-541`, `facturen.mjs:433`).
  - Audit `factuur.credit_concept` met het aantal tekens van de reden, niet de reden zelf (`facturen.mjs:574`).
  - De database: een creditnota heeft altijd `credit_van` en andersom (`migraties/011-facturen.sql:48`).
- **Gegevens:** schrijft `factuur`, `factuur_regel`.
- **Toets:** `toets.mjs:824-835` (FAC-05); `toets.mjs:2899` (gedeeltelijke credit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/credit'` | `facturen.mjs:558` |
| Vrijgeven bij uitgifte | `facturen.mjs:542` |
| `creditVenster` | `sales/schermen.js:2024` |
