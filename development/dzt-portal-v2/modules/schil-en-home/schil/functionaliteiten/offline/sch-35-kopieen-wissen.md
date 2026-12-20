# SCH-35 Kopieën wissen bij een ander account, de schakelaar uit of geen toegang

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kopieën op het toestel gaan vanzelf weg als de server zegt dat offline uit staat, als een ander account zich meldt, als een kopie te oud is, als de server een pad weigert of als het account geen toegang meer heeft.
- **Stand in v1:** aan zodra `dzt-schil.js` laadt; het wissen bij de schakelaar uit werkt juist als de flag `portaal.offline` uit staat (`dzt-schil.js:402`). `[gecontroleerd]`.
- **Wie:** geen recht; het script doet dit op het toestel.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen eigen route. `na` (`dzt-schil.js:400-407`), `vergeet` (`dzt-schil.js:346-352`), `opSlot` (`dzt-schil.js:357-360`).
- **Regels:** `na` doet niets zonder geheel getal als `id` of als `/api/ik` uit de kopie kwam (`dzt-schil.js:401`). Zonder `portaal_offline`: alles onder `dzt.off.` weg, de kennisartikelen weg en geen paden meer (`dzt-schil.js:402`). Een ander `id` dan `dzt.off.wie`: de kopieën en de kennisartikelen weg (`dzt-schil.js:403`). Kopieën ouder dan 14 dagen gaan weg (`dzt-schil.js:404`). `vergeet` na 403 of 404 als JSON: de kopie van dat pad weg; is het pad `/api/ik`, dan alles weg (`dzt-schil.js:350-351`, `dzt-schil.js:463`). `opSlot` na 403 op `/api/ik`: laadt `/opslot.js` één keer (`dzt-schil.js:358-359`); dat script hoort bij de module identiteit en wist ook de kopieën van Uren, Service en Command. Volgens het commentaar roepen Service, Uren en Command `na` en `opSlot` ook zelf aan (`dzt-schil.js:224`, `dzt-schil.js:356`); bevestigd voor de aanroepen in `portaal/toets.mjs:400-401` en `portaal/toets.mjs:444-445`.
- **Gegevens:** geen tabel; `localStorage` onder `dzt.off.` en de Cache-opslag `dzt-kennis`.
- **Toets:** `portaal/toets.mjs:125`, `portaal/toets.mjs:444`.
- **Zekerheid:** `[gecontroleerd]`; `opslot.js` zelf is alleen op de kop gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `na` | `dzt-schil.js:400` |
| `vergeet` | `dzt-schil.js:346` |
| `opSlot` | `dzt-schil.js:357` |
| `weg`, `kennisWeg` | `dzt-schil.js:243`, `dzt-schil.js:249` |
