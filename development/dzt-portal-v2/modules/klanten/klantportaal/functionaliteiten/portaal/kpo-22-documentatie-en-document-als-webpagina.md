# KPO-22 Documentation: documenten, links, rapporten en een document als webpagina

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder Documentation de documenten (systeemdocumentatie per project, PDF's met soort Overig, links) en de rapporten. Een document opent als pagina in het portaal met Download PDF: met HTML in een afgeschermd frame, zonder HTML de PDF in de browser.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#docs` (`klantportaal/scherm.js:678-694`), `/mijn#document/<id>` (`klantportaal/scherm.js:376-386`).
- **Routes, functie of taak:** `GET /api/mijn`, deel documenten en links (`klantportaal/routes.mjs:309-310`, `klantportaal/routes.mjs:355`); `GET /api/mijndocument/:id` met of zonder `?vorm=web` (`klantportaal/routes.mjs:429-440`); `webHtml` (`klantportaal/routes.mjs:86-93`).
- **Regels:** dezelfde grens als de lijst: `zicht = 'openbaar'`, deze klant, een opleverrapport alleen getekend; niet bij alleen offertes (`klantportaal/routes.mjs:431-433`). De webversie alleen als er HTML is (`klantportaal/routes.mjs:434`). `webHtml` zet verwijzingen naar `offertekit/assets/` om: Poppins naar `/fonts/`, een PNG naar een data-URL, de rest valt weg; er komt stijl voor een smal scherm bij (`klantportaal/routes.mjs:85-93`). De webversie gaat met een CSP zonder scripts en met `sandbox allow-same-origin` (`klantportaal/routes.mjs:437-438`). Op Android toont het scherm voor een PDF alleen de knop (`klantportaal/scherm.js:383`). Links zijn `projectdoc`-rijen van soort `document` met een link (`klantportaal/routes.mjs:355`).
- **Gegevens:** leest `klant_document` (`pdf`, `html`), `oplevering`, `projectdoc`.
- **Toets:** `klantportaal/toets.mjs:61`, `klantportaal/toets.mjs:207`, `klantportaal/toets.mjs:223`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/mijndocument/:id'`, `webHtml`, `SCHERM` | `klantportaal/routes.mjs:429`, `:86`, `:85` |
| `documenten`, `documentDetail`, `docOpen` | `klantportaal/scherm.js:678`, `:376`, `:21` |
