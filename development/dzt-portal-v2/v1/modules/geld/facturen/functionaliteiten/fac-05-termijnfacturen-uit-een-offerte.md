# FAC-05 Termijnfacturen uit een offerte met akkoord

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een offerte met akkoord de conceptfacturen per termijn volgens het betalingsschema maken. Het maken zelf staat in `termijnen.mjs` (module Offertes); deze module levert de route.
- **Stand in v1:** aan (`facturen.mjs:335-340`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:328`).
- **Schermen:** knop Factuur maken op een offerte met akkoord zonder factuur (`sales/schermen.js:916-919`); de knoppen per termijnfactuur op de offerte (`sales/schermen.js:915`).
- **Routes, functie of taak:** `POST /api/facturen` met `offerte_id` (`facturen.mjs:336-340`), dat `maakTermijnFacturen` aanroept (`termijnen.mjs:72`).
- **Regels:**
  - Met `offerte_id` mogen `project_id`, `klant_id` en vrije regels niet meekomen, anders 400 (`facturen.mjs:337`).
  - Het antwoord geeft het id van de eerste termijnfactuur en het aantal (`facturen.mjs:339`).
  - Per offerte en termijn hooguit één niet-geannuleerde factuur (`migraties/1013-termijnen-en-verwijderen.sql:19-21`); een termijn ligt tussen 1 en 6 (`migraties/1013-termijnen-en-verwijderen.sql:17-18`).
  - Wat `maakTermijnFacturen` verder controleert, is niet nagelezen `[onbekend]`.
- **Gegevens:** schrijft `factuur`, `factuur_regel` (via `termijnen.mjs`).
- **Toets:** `toets-offerteimport.mjs:257` en `toets-offerteimport.mjs:260` (geen bedrag, al gefactureerd); `termijnen-toets.mjs` (niet nagelezen).
- **Zekerheid:** `[gecontroleerd]` voor de route in `facturen.mjs`; `[onbekend]` voor wat `termijnen.mjs` doet.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `offerte_id` | `facturen.mjs:336` |
| `maakTermijnFacturen` | `termijnen.mjs:72` |
