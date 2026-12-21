# PRJ-11 Een PDF delen met de klant (Mijn DZT)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een PDF (document of rapport) bij het project zetten, zodat de klant hem in Mijn DZT ziet en hij op de klantkaart staat.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:230`).
- **Wie:** de eigenaar of de leider van dit project, alleen zolang het project loopt (`magDelen`, `werk/projecten.mjs:229-236`).
- **Schermen:** Werk, projectpagina, blok Reports, knop PDF delen met de klant, als `mag_delen` waar is (`werk/scherm.js:3651`, `deelPdf`, `werk/scherm.js:3963-3977`). Het scherm weigert een bestand boven 10 MB (`werk/scherm.js:3972`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/klantdocument` (`werk/projecten.mjs:536-548`).
- **Regels:**
  - Soort `overig` of `rapport` (`werk/projecten.mjs:538`); titel 1 tot 200 tekens (`werk/projecten.mjs:539`); zicht `openbaar`, `intern` of `vertrouwelijk`, standaard `openbaar` (`werk/projecten.mjs:540`, `werk/projecten.mjs:545`).
  - De PDF komt uit `pdfUit` (`klanten/documenten.mjs`; `werk/projecten.mjs:541`). Dezelfde PDF (zelfde `pdf_sha256`) bij dezelfde klant wordt er één: het antwoord zegt `bestond` (`werk/projecten.mjs:542-543`).
  - Bron `upload`, datum vandaag, `gemaakt_door` de aanvrager. Audit `document.opgeslagen` met het aantal bytes (`werk/projecten.mjs:544-546`).
- **Gegevens:** schrijft `klant_document`, `audit_event`.
- **Toets:** `klantportaal/toets.mjs:501-506`.
- **Zekerheid:** `[gecontroleerd]`; de keuring in `pdfUit` is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/klantdocument'`, `magDelen` | `werk/projecten.mjs:536`, `werk/projecten.mjs:229` |
| `deelPdf`, `reportsBlok` | `werk/scherm.js:3963`, `werk/scherm.js:3633` |
