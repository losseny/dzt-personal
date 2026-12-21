# FAC-16 Pro forma van een concept

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een concept een pro-forma-PDF maken: geen nummer uit de reeks, geen watermerk, het kenmerk `PF-<concept-id>`, de tekst dat het geen factuur is en de betaalgegevens. Er wordt niets bewaard behalve een auditregel.
- **Stand in v1:** aan (`facturen.mjs:553-555`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:209`).
- **Schermen:** knop Pro forma op een concept, in een nieuw tabblad (`sales/schermen.js:1952`). Via Claude geeft de tool `factuur_proforma` de link (`urenmcp/mcp.mjs:639-646`).
- **Routes, functie of taak:** `GET /api/facturen/:id/proforma` (`facturen.mjs:555`) met `conceptPdf(ik, id, true)` (`facturen.mjs:208-222`); de opmaak in `factuurHtml` met `proforma` (`factuur_pdf.mjs:63`, `factuur_pdf.mjs:93`, `factuur_pdf.mjs:95`, `factuur_pdf.mjs:115`).
- **Regels:**
  - Alleen van een concept, anders 409 "een pro forma maak je van een concept"; met `proforma` slaat de route de opgeslagen PDF over (`facturen.mjs:212-213`).
  - Kenmerk `PF-<id>`; bestandsnaam `pro-forma-PF-<id>.pdf` (`facturen.mjs:214`, `facturen.mjs:221`).
  - Een GET-verzoek schrijft audit `factuur.proforma` met het totaal (`facturen.mjs:220`).
  - Geen watermerk (`factuur_pdf.mjs:93`); de betaalregel zonder vervaldatum met het PF-kenmerk (`factuur_pdf.mjs:48`, `factuur_pdf.mjs:115`).
- **Gegevens:** leest `factuur`, `factuur_regel`, `klant`, `instelling`; schrijft `audit_event`.
- **Toets:** `toets.mjs:638-640` (PF-nummer, niets vastgelegd); `urenmcp/toets.mjs:754`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/facturen/:id/proforma'` | `facturen.mjs:555` |
| Teksten pro forma | `factuur_pdf.mjs:47-48`, `factuur_pdf.mjs:53-54` |
