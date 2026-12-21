# FAC-26 Export voor de boekhouding (CSV)

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een CSV-bestand met alle uitgegeven facturen en creditnota's in een periode, voor de boekhouding in Exact: nummer, soort, datums, klant, btw-nummer, KvK, btw-behandeling, netto, btw, totaal, wat gecrediteerd wordt, omschrijving, betaaldatum en de sha256 van de PDF.
- **Stand in v1:** aan (`facturen.mjs:649-661`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:651`).
- **Schermen:** links vorige maand en het gekozen jaar onder het overzicht Facturen (`sales/schermen.js:1556-1559`).
- **Routes, functie of taak:** `GET /api/factuurexport?van=&tot=` (`facturen.mjs:650`); de cel-opmaak `csvCel` (`facturen.mjs:138-139`) en `centNl` (`facturen.mjs:103`).
- **Regels:**
  - `van` en `tot` zijn datums en `van` ligt niet na `tot`, anders 400 (`facturen.mjs:652-653`).
  - Alleen status `uitgegeven` met een factuurdatum in de periode, gesorteerd op nummer (`facturen.mjs:654-655`).
  - Klant, bedragen, omschrijving en het gecrediteerde nummer komen uit de snapshot, niet uit de huidige gegevens (`facturen.mjs:657-658`).
  - Bedragen als `-123,45`; scheidingsteken puntkomma; regeleinde CRLF; met BOM; bestandsnaam `facturen-<van>-<tot>.csv` (`facturen.mjs:658-660`).
  - Een cel die begint met `=`, `+`, `-`, `@`, tab of CR krijgt een apostrof ervoor, behalve een bedrag (`facturen.mjs:138-139`).
- **Gegevens:** leest `factuur`.
- **Toets:** `toets.mjs:735-738`; `toets.mjs:2956-2957` (creditbedrag blijft een getal).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/factuurexport'`, `csvCel` | `facturen.mjs:650`, `facturen.mjs:139` |
