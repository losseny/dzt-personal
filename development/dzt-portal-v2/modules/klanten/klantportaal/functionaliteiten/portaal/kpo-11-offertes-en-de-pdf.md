# KPO-11 Quotes: de offertes en de PDF van een versie

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de uitgegeven offerteversies van de klant met nummer, versie, onderwerp, bedrag excl. btw, stand, datum en besluit, met de PDF en, als er een webpagina is, de knop Open quote.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** de lijst: wie het portaal ziet; bedrag en PDF alleen de klant zelf en de eigenaar (`klantportaal/routes.mjs:204`, `klantportaal/routes.mjs:444`).
- **Schermen:** `/mijn#quotes` (`klantportaal/scherm.js:457-470`).
- **Routes, functie of taak:** `GET /api/mijn`, deel offertes (`klantportaal/routes.mjs:267-271`); `GET /api/mijnofferte/:id` (`klantportaal/routes.mjs:443-449`).
- **Regels:** alleen versies uit `offerte_versie` (uitgegeven), nooit een concept (`klantportaal/routes.mjs:266`). Het bedrag is `netto_cent`; zonder bedrag blijft het leeg en toont het scherm "see PDF" of "Amount in the PDF", nooit € 0 (`klantportaal/routes.mjs:38-39`, `klantportaal/scherm.js:13`, `klantportaal/scherm.js:464`). De webpagina staat erbij als er een lopende `offerte_web` voor die versie is (`klantportaal/routes.mjs:268`, `klantportaal/routes.mjs:271`). De PDF alleen van een versie van deze klant, `cache-control: private, no-store` (`klantportaal/routes.mjs:446-448`). Stand op het scherm: Awaiting your approval, Accepted, Declined, Expired (`klantportaal/scherm.js:26`).
- **Gegevens:** leest `offerte`, `offerte_versie` (`pdf`), `offerte_web`.
- **Toets:** `klantportaal/toets.mjs:154`, `klantportaal/toets.mjs:45`, `klantportaal/toets.mjs:317`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/mijnofferte/:id'`, `nettoVoorKlant` | `klantportaal/routes.mjs:443`, `klantportaal/routes.mjs:39` |
| `offertes`, `OFFERTE` | `klantportaal/scherm.js:457`, `klantportaal/scherm.js:26` |
