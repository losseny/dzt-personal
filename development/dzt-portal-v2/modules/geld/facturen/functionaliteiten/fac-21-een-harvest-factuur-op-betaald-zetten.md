# FAC-21 Een Harvest-factuur op betaald zetten

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een open factuur uit het Harvest-archief in het portaal op betaald zetten, of weer open. Harvest zelf blijft alleen lezen; de stand staat in eigen kolommen naast de Harvest-velden. Kan ook met een commando op de pc.
- **Stand in v1:** aan (`facturen.mjs:589-591`, `facturen.mjs:64-82`). `[gecontroleerd]`.
- **Wie:** `factuur.betaling` (`facturen.mjs:66`). Het commando doet het als het account van de eigenaar (`scripts/harvest-betaald.mjs:14-17`).
- **Schermen:** knop Betaald per Harvest-rij in het overzicht, met Ongedaan in de melding (`sales/schermen.js:1396-1398`, `sales/schermen.js:1433-1434`). Commando `node scripts/harvest-betaald.mjs <nummer> <JJJJ-MM-DD|ongedaan>` (`scripts/harvest-betaald.mjs:3`).
- **Routes, functie of taak:** `POST /api/harvestbetaling` (`facturen.mjs:591`) met `harvestBetaling` (`facturen.mjs:65`).
- **Regels:**
  - `nummer` is tekst van 1 tot 30 tekens uit cijfers, letters en streepjes (`facturen.mjs:67`); `betaald_op` een datum of null (`facturen.mjs:68`).
  - Het nummer mag niet ook als uitgegeven portaalfactuur bestaan; geen rij geeft 404, meer dan één 409 (`facturen.mjs:69-72`).
  - Alleen een Harvest-factuur met stand `open`, anders 409 (`facturen.mjs:73`). Een factuur die in het portaal al op betaald staat, heeft in Harvest nog stand `open` en is dus weer open te zetten.
  - De datum ligt tussen de factuurdatum en vandaag in Amsterdam (`facturen.mjs:74`).
  - Zet `portaal_betaald_op`, wie en `portaal_betaald_gezet` (het moment, voor de verzending naar Exact; bij null gewist) (`facturen.mjs:75-77`).
  - Audit `harvestfactuur.betaling` met alleen de datum (`facturen.mjs:78`).
  - Teruglezen: wijkt de opgeslagen datum af, dan 500 (`facturen.mjs:79-80`).
- **Gegevens:** schrijft `harvest_factuur` (kolommen uit `migraties/1375-harvest-betaald-portaal.sql:4`, `migraties/1375-harvest-betaald-portaal.sql:10`); leest `factuur`.
- **Toets:** `toets.mjs:708`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `harvestBetaling` | `facturen.mjs:65` |
| Het commando | `scripts/harvest-betaald.mjs:1` |
