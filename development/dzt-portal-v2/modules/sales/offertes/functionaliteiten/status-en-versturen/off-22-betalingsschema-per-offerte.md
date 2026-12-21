# OFF-22 Betalingsschema per offerte

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het betalingsschema (termijnen in procenten met een omschrijving) dat voor een offerte geldt: dat van de offerte, anders dat van
  de klant, anders de standaard. Per offerte aan te passen tot akkoord. Wijkt het af van de standaard, dan staat het als zin onder het totaal
  in de PDF.
- **Stand in v1:** aan in de server (`sales.mjs:869-879`). De kaart Betaling in het scherm (`betaalKaart`, `sales/schermen.js:242-253`) staat
  op `sales/schermen.js:961` achter een `//` en wordt niet getoond; in de gelezen code roept geen ander scherm de route aan (zoeken op
  `/schema` in `.js` en `.mjs`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:870`); het geldende schema staat in `GET /api/offertes/:id` voor wie mag lezen (`sales.mjs:706-708`).
- **Schermen:** geen zichtbaar scherm (zie Stand).
- **Routes, functie of taak:** `POST /api/offertes/:id/schema` (`sales.mjs:869`); `leesSchema`, `keurSchema`, `geldendSchema`, `schemaZin`,
  `schemaKort`, `isStandaard` (`termijnen.mjs:21-66`).
- **Regels:** niet meer na akkoord (`sales.mjs:872`). Leeg of null zet het schema van de offerte uit (`sales.mjs:873-875`,
  `termijnen.mjs:23`). Een getypt schema als "50/40/10", "50 40 10" of "30 bij opdracht / 70 bij oplevering"; een komma is een decimaalteken
  (`termijnen.mjs:21-31`). 1 tot 6 termijnen, elk groter dan nul, samen precies 100 procent, omschrijving tot 80 tekens
  (`termijnen.mjs:36-41`). Zonder omschrijving vult de code standaardnamen in (`termijnen.mjs:33`). De standaard is 40/40/20 met vaste
  omschrijvingen (`termijnen.mjs:15`); de standaard komt niet in de PDF omdat die in de voorwaarden staat (`sales.mjs:1086-1088`,
  `termijnen.mjs:16-17`). In het Engels worden de standaardomschrijvingen vertaald (`termijnen.mjs:18`, `termijnen.mjs:47-51`). Een vaste
  betaalregel in de opmerkingen valt weg als het schema onder het totaal staat (`sales.mjs:137-138`). Audit `offerte.schema` met het aantal
  termijnen (`sales.mjs:876`).
- **Gegevens:** `offerte.betaalschema`, `klant.betaalschema` (`migraties/1013-termijnen-en-verwijderen.sql:9-10`).
- **Toets:** `termijnen-toets.mjs`, `toets.mjs:1443-1447`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/schema'` | `sales.mjs:869` |
| `STANDAARD_SCHEMA`, `leesSchema`, `geldendSchema` | `termijnen.mjs:15`, `termijnen.mjs:21`, `termijnen.mjs:62` |
| `betaalKaart` (niet getoond) | `sales/schermen.js:242`, `sales/schermen.js:961` |
