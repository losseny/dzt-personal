# FAC-29 Geld als eenheid: hele centen

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gedeelde rekenregels voor geld in het hele portaal. Bedragen zijn hele centen: binnen de code als `bigint`, in JSON en SQL als tekst met een geheel getal ("123456" is € 1.234,56). Er wordt nooit met een gewoon JavaScript-getal gerekend. De module levert invoer lezen, weergave, optellen, afronden en btw.
- **Stand in v1:** aan (`geld.mjs`). `[gecontroleerd]`.
- **Wie:** geen recht; een bibliotheek.
- **Schermen:** geen scherm. Het scherm heeft eigen hulpen met dezelfde regel (`sales/schermen.js:24-36`).
- **Routes, functie of taak:** `parseEur` (`geld.mjs:16-26`), `centNaarTekst` (`geld.mjs:29`), `centUit` (`geld.mjs:32-36`), `eurTekst` (`geld.mjs:39-44`), `somCent` (`geld.mjs:46-50`), `rondDeling` (`geld.mjs:53-57`), `btwCent` (`geld.mjs:60-63`); de zelftoets met `--toets` (`geld.mjs:65-92`).
- **Regels:**
  - Grens: hooguit twintig cijfers, gelijk aan `numeric(20,0)` in PostgreSQL; daarbuiten een fout (`geld.mjs:3`, `geld.mjs:10-14`).
  - `parseEur` leest drie vormen: `canonical` (1234.56), `nl-NL` (1.234,56) en `en-GB` (1,234.56); hooguit twee decimalen; hooguit 64 tekens; geen tab of regeleinde; geen euroteken, exponent of haakjes (`geld.mjs:4-8`, `geld.mjs:16-26`, `geld.mjs:75-76`).
  - `centUit` weigert alles wat geen geheel getal als tekst of `bigint` is, ook een voorloopnul (`geld.mjs:32-36`, `geld.mjs:83`).
  - `eurTekst` alleen voor weergave, met punt per duizendtal en komma voor de centen (`geld.mjs:38-44`).
  - `rondDeling`: één keer afronden, half van nul af (`geld.mjs:52-57`).
  - `btwCent`: btw over het netto, tarief in basispunten van 0 tot 9999, één keer afgerond (`geld.mjs:59-63`). Een factuur rekent btw één keer op het totaal (`facturen.mjs:105-109`).
  - In facturen: minuten maal uurtarief gedeeld door 60 met `rondDeling` (`facturen.mjs:90`); het btw-tarief per behandeling: `nl` 2100, `verlegd_eu` 0, `export` 0 (`facturen.mjs:23`).
- **Gegevens:** geen tabellen.
- **Toets:** `node geld.mjs --toets` in de keten (`package.json:18`, `geld.mjs:65-92`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `parseEur`, `btwCent`, `rondDeling` | `geld.mjs:16`, `geld.mjs:60`, `geld.mjs:53` |
| Gebruikers van `geld.mjs` | `facturen.mjs:13`, `factuur_pdf.mjs:16`, `sales.mjs:20`, `harvest.mjs:14`, `termijnen.mjs:11`, `vandaag/open.mjs:19`, `financien/kern.mjs:14`, `financien/routes.mjs:17`, `payroll/payroll.mjs:21`, `declaraties/bundel.mjs:20` |
