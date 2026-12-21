# BNK-14 Een AMEX-afschrift inlezen (CSV of PDF)

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De route staat in `ritten.mjs`, dat bij de module Ritten en reiskosten hoort. Hier kort, omdat het inlezen het begin is van AMEX per periode.

- **Wat:** de eigenaar leest de export van American Express in als CSV of het maandafschrift als PDF. Daarna koppelt het portaal ritten en bonnen, past onthouden categorieën toe, deelt regels in en vraagt op de achtergrond een voorstel van het model.
- **Stand in v1:** aan (`ritten.mjs:384-419`).
- **Wie:** alleen de eigenaar: geen agent, `cc.eigenaar` en het e-mailadres van de eigenaar (`ritten.mjs:169`).
- **Schermen:** AMEX, invoerveld (`sales/schermen.js:1177-1184`); Ritten (`ritten/schermen.js:246`, module Ritten en reiskosten).
- **Routes, functie of taak:** `POST /api/amexinvoer` (`ritten.mjs:384`); `leesAmex` (`ritten.mjs:104`) voor de CSV; `pdfWoorden` en `leesAfschrift` voor de PDF (BNK-15).
- **Regels:**
  - De server leest voor deze route een verzoek tot 4.200.000 tekens (`server.mjs:1621`). Hooguit 20.000 regels (`ritten.mjs:391`).
  - Elke import krijgt een rij in `amex_import` (`ritten.mjs:392`). Een regel met een bestaande sleutel wordt overgeslagen (`ritten.mjs:403-404`).
  - Bij een PDF komt een regel er niet bij als er al evenveel regels staan met dezelfde dag, hetzelfde bedrag en dezelfde eerste acht tekens van de omschrijving, ook uit een CSV (`ritten.mjs:396-401`).
  - Daarna in deze volgorde: koppelen aan ritten en bonnen (`koppelAmex`, `ritten.mjs:407`), onthouden categorieën (BNK-10, `ritten.mjs:408`), indelen (BNK-20, met `agendaProjecten`; een fout bij de agenda laat de import heel, `ritten.mjs:410`), audit `amex.import` (`ritten.mjs:411`) en met een model op de achtergrond `voorstelRonde` (BNK-21, `ritten.mjs:414-417`).
- **Gegevens:** schrijft `amex_import`, `amex_transactie`, `rit.amex_id`, `declaratie.amex_id`.
- **Toets:** `toets.mjs:2130-2142` (CSV, dubbel inlezen, alleen de eigenaar); `amex/toets.mjs:219` (dezelfde PDF nog eens).
- **Zekerheid:** `[gecontroleerd]` op de gelezen regels van `ritten.mjs` (384-419, 104-141, 169); de rest van `ritten.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexinvoer'`, `leesAmex`, `koppelAmex` | `ritten.mjs:384`, `ritten.mjs:104`, `ritten.mjs:129` |
| invoer op het scherm | `sales/schermen.js:1179` |
