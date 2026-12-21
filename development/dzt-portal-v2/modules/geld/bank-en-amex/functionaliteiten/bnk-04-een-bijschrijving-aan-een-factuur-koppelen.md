# BNK-04 Een bijschrijving aan een factuur koppelen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker bevestigt dat een bijschrijving bij een factuur hoort. De factuur staat daarna op betaald op de boekdatum.
- **Stand in v1:** aan (`bank.mjs:337-341`).
- **Wie:** `factuur.betaling` (`bank.mjs:338`); alleen het account van de eigenaar houdt dit recht (`server.mjs:322`, `server.mjs:524`).
- **Schermen:** Analyse, knop Factuur <nummer> bij een voorstel (`sales/schermen.js:1013-1017`, `sales/schermen.js:1029`).
- **Routes, functie of taak:** `POST /api/banktransacties/:id/koppel` (`bank.mjs:337`), `koppel` (`bank.mjs:183-198`).
- **Regels:**
  - `factuur_id` is verplicht (`bank.mjs:339`). De transactie moet bestaan (404) en nog niet gekoppeld zijn (409) (`bank.mjs:184-186`).
  - De factuur is uitgegeven, van de soort `factuur`, nog niet betaald en niet volledig gecrediteerd (`bank.mjs:187-190`).
  - Het bedrag is gelijk aan het open bedrag; een deelbetaling kan niet worden gekoppeld (`bank.mjs:191`).
  - De boekdatum ligt niet vóór de factuurdatum (`bank.mjs:192`).
  - Schrijft de koppeling met wie en wanneer, zet de factuur op betaald op de boekdatum met de notitie "bank <datum> (<referentie>)" van hooguit 300 tekens en verhoogt `row_version` (`bank.mjs:193-195`).
  - Een factuur hangt aan hooguit één transactie (unieke index, `migraties/021-bank-en-geld.sql:50`).
  - Audit `bank.gekoppeld` (`bank.mjs:196`).
  - Losmaken gebeurt bij de factuur: terug naar niet betaald wist de koppeling (`facturen.mjs:605`, module Facturen).
- **Gegevens:** schrijft `bank_transactie`, `factuur`.
- **Toets:** `toets.mjs:793-797`, `toets.mjs:2952` (volledig gecrediteerd).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/banktransacties/:id/koppel'`, `koppel` | `bank.mjs:337`, `bank.mjs:183` |
| de knop | `sales/schermen.js:1013` |
