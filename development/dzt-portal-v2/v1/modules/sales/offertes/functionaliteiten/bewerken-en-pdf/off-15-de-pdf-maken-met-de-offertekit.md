# OFF-15 De PDF maken met de offertekit

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een concept de PDF bouwen met de offertekit: HTML bouwen, met Chrome headless naar PDF, de navy rail erop, de controle van de
  kit, de voorwaarden erachter (OFF-16). De server vergelijkt daarna de totalen van de kit met zijn eigen centenberekening. De uitkomst
  (groen of rood, met de regels) en de HTML van dezelfde bouw worden bij de offerte bewaard.
- **Stand in v1:** aan (`sales.mjs:1078-1102`). Het scherm toont de uitkomst als melding (`sales/schermen.js:899-900`); de kaart met de
  regels van de controle staat op `sales/schermen.js:961` achter een `//` en wordt niet getoond. `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:1079`).
- **Schermen:** knop Opslaan en PDF maken in `toonOfferte` (`sales/schermen.js:899`).
- **Routes, functie of taak:** `POST /api/offertes/:id/pdf` (`sales.mjs:1078`); `offerteSpec` (`sales.mjs:111-143`), `maakPdf`
  (`sales.mjs:147-178`), `offerte_pdf.py`, `offertekit/kit/build.py:273` (`build_doc`), `offertekit/kit/verify.py:40` (`verify_doc`).
- **Regels:**
  - geen import en alleen een concept (`sales.mjs:1081-1082`); titel, korte naam, scope, factuur aan en minstens één regel zijn nodig, geldig
    tot niet vóór de datum (`sales.mjs:1083-1084`);
  - het betalingsschema komt onder het totaal als het afwijkt van de standaard (`sales.mjs:1086-1088`, OFF-22);
  - foto's en specs per product komen in de regel, hooguit drie foto's (`sales.mjs:88-93`, `sales.mjs:1089`);
  - een regel `## Kop` met bedrag 0 is een groepskop (`sales.mjs:121`, `sales.mjs:135`);
  - bij een raming: geen geldig tot maar het prijspeil (het jaar van de datum) en de woorden van een raming (`sales.mjs:118-119`,
    `offertekit/kit/build.py:85-101`);
  - één PDF tegelijk, na 150 seconden gestopt (met de kinderprocessen) (`sales.mjs:145-158`, `sales.mjs:165`);
  - Python komt uit `UREN_PYTHON`, anders een vast pad op de machine (`sales.mjs:35`);
  - de kit controleert het aantal pagina's (drie, of tien bij lang of met hoofdstukken), de vulling van de laatste pagina, elk eurobedrag tegen
    de verwachte set en de verboden termen (`offertekit/kit/verify.py:40-95`, `offerte_pdf.py:35`, `offerte_pdf.py:96`,
    `offertekit/kit/common.py:17`);
  - de server rekent in centen; wijkt het totaal van de kit af, dan is de controle rood (`sales.mjs:1090-1096`);
  - de HTML wordt bewaard als hij 20 tot 6.000.000 tekens is (`sales.mjs:1098`, `migraties/1300-offerte-html-groter.sql:4`);
  - `controle` krijgt `ok`, de regels, het aantal pagina's en `KIT_VERSIE` (een hash over de vier kitbestanden) (`sales.mjs:1096`,
    `sales.mjs:39`);
  - audit `offerte.pdf_gemaakt` met de sha256 (`sales.mjs:1100`).
- **Gegevens:** schrijft `offerte.pdf`, `controle`, `html`, `pdf_gemaakt`; leest `offerte_tekening`, `product_media`, `klant` (schema).
- **Toets:** `toets.mjs:1418`, `toets.mjs:1436-1441`, `toets.mjs:1472-1485` (de echte kit één keer), `toets-offerteimport.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor `sales.mjs` en `offerte_pdf.py`; van de kit zijn alleen `verify.py:1-100` en delen van `build.py`
  gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/pdf'`, `offerteSpec`, `maakPdf`, `KIT_VERSIE` | `sales.mjs:1078`, `sales.mjs:111`, `sales.mjs:147`, `sales.mjs:39` |
| `main`, `hoofdstukken`, `print_pdf` | `offerte_pdf.py:74`, `offerte_pdf.py:50`, `offerte_pdf.py:39` |
| `build_doc`, `verify_doc`, `apply_rail` | `offertekit/kit/build.py:273`, `offertekit/kit/verify.py:40`, `offertekit/kit/rail.py:52` |
