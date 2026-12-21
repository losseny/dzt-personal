# PDO-16 Een apparaat vervangen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vastleggen dat op dezelfde plek een ander apparaat hangt: nieuw merk, model of serienummer, met een reden en een ticket. De regel blijft de plek; de wissel komt in de vervanghistorie.
- **Stand in v1:** aan (`werk/projectdoc.mjs:351-366`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:352`, `server.mjs:343`).
- **Schermen:** Werk, apparaatprofiel, blok Vervangen met de knop Vervangen… en de lijst van eerdere vervangingen (`werk/scherm.js:3126-3132`); het formulier `vervangBlad` (`werk/scherm.js:2890-2898`).
- **Routes, functie of taak:** `POST /api/projectdocrij/:id/vervang` (`werk/projectdoc.mjs:351`); ook `PUT /api/projectdocrij/:id` schrijft een vervanging bij een wissel van merk, model of serie (PDO-12).
- **Regels:** `row_version` verplicht en gelijk (`werk/projectdoc.mjs:353`). Minstens één nieuwe ingevulde waarde die anders is (`werk/projectdoc.mjs:355-356`). Reden hooguit 500 tekens; ticket leeg of een sleutel als `SER-123` (`werk/projectdoc.mjs:357-359`). Altijd een rij in `projectdoc_vervanging` met oud en nieuw (`werk/projectdoc.mjs:99-103`, `werk/projectdoc.mjs:363`). Audit `projectdoc.vervang` (`werk/projectdoc.mjs:364`). Het commentaar zegt dat een herstelde tikfout in het model ook als vervanging telt (`werk/projectdoc.mjs:96`).
- **Gegevens:** schrijft `projectdoc`, `projectdoc_vervanging`.
- **Toets:** `werk/toets-projectdoc.mjs:527`, `werk/toets-projectdoc.mjs:542`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectdocrij/:id/vervang'`, `HANGT`, `vervangBlad` | `werk/projectdoc.mjs:351`, `werk/projectdoc.mjs:97`, `werk/scherm.js:2890` |
