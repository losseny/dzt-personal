# FAC-20 Een factuur op betaald zetten

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een uitgegeven portaalfactuur op betaald zetten met een datum en een notitie, of terug naar open ("toch niet betaald"). Terug naar open maakt ook een gekoppelde bijschrijving van de bank los.
- **Stand in v1:** aan (`facturen.mjs:593-608`). `[gecontroleerd]`.
- **Wie:** `factuur.betaling` (`facturen.mjs:595`).
- **Schermen:** kaart Betaling op een uitgegeven factuur met een datumveld, Betaald en Toch niet betaald (`sales/schermen.js:1967-1973`); knop Betaald per rij in het overzicht, met datum standaard vandaag en Ongedaan in de melding (`sales/schermen.js:1393-1406`, `sales/schermen.js:1433-1434`).
- **Routes, functie of taak:** `POST /api/facturen/:id/betaling` (`facturen.mjs:594`).
- **Regels:**
  - `betaald_op` is een datum of null; notitie hooguit 300 tekens (`facturen.mjs:596-597`).
  - Alleen een uitgegeven factuur, anders 409 (`facturen.mjs:600`).
  - De datum ligt tussen de factuurdatum en vandaag in Amsterdam, anders 400 (`facturen.mjs:601`).
  - Bij null worden wie en de notitie gewist (`facturen.mjs:602-603`) en raakt een gekoppelde `bank_transactie` zijn koppeling kwijt (`facturen.mjs:604-605`).
  - Een trigger zet `betaald_gezet` op het moment van op betaald zetten en wist het bij terug naar open (`migraties/1375-harvest-betaald-portaal.sql:11-18`); dat moment gebruikt de verzending naar Exact (module Inkoop) (`migraties/1375-harvest-betaald-portaal.sql:6-9`).
  - De database weigert betaald op een factuur die niet uitgegeven is (`migraties/1375-harvest-betaald-portaal.sql:28-30`).
  - Audit `factuur.betaling` met de datum (`facturen.mjs:606`).
- **Gegevens:** schrijft `factuur`, `bank_transactie`.
- **Toets:** `toets.mjs:740-749`; `toets.mjs:820` (een concept is niet te betalen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/betaling'` | `facturen.mjs:594` |
| `fxBetaald` | `sales/schermen.js:1394` |
| Trigger `a_factuur_betaald_gezet` | `migraties/1375-harvest-betaald-portaal.sql:18` |
