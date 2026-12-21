# KLA-25 Rapport bewerken als webpagina

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de tekst van een rapport of verslag dat uit HTML komt, aanpassen in de browser en opslaan; de PDF wordt opnieuw gemaakt.
- **Stand in v1:** achter de flag `werk` (via `klantVoor`, `klanten/team.mjs:66-69`, `klanten/team.mjs:276`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, niet de rollen stagiair of partner, niet bij een rapport met bron `oplevering` of `care` (`klanten/team.mjs:32`, `klanten/team.mjs:284`).
- **Schermen:** de webpagina van KLA-24, knoppen Bewerken en Opslaan (`klanten/team.mjs:44-59`).
- **Routes, functie of taak:** `POST /api/werkklant/:id/documenthtml` (`klanten/team.mjs:275-294`), `schoneHtml` (`klanten/team.mjs:35-41`).
- **Regels:** `d`, `row_version` en `html` nodig (`klanten/team.mjs:277`); de HTML tot 4000000 tekens en zonder script, iframe, object, embed, form, base, link, meta-refresh, handlers, `javascript:`, `file:`, `@import`, `srcset` of bronnen en `url()` naar buiten (`klanten/team.mjs:36-38`); de balk, het script en `contenteditable` gaan eruit voor het opslaan (`klanten/team.mjs:39-40`, `klanten/team.mjs:57`); 409 als iemand anders het rapport intussen opsloeg (`klanten/team.mjs:285`, `klanten/team.mjs:290`); dezelfde HTML schrijft niets (`klanten/team.mjs:286`); eerst de PDF maken zonder slot, dan schrijven alleen bij dezelfde `row_version` (`klanten/team.mjs:279`, `klanten/team.mjs:287-289`); de vorige HTML gaat naar `klant_document_versie` (`klanten/team.mjs:291`). Audit `klant_document.bewerkt` (`klanten/team.mjs:292`). Het verzoek mag hooguit 14500000 bytes zijn (`server.mjs:1621`). Niets gaat vanzelf naar de klant (`klanten/team.mjs:263`).
- **Gegevens:** schrijft `klant_document` (`html`, `pdf`, `pdf_sha256`, `row_version`; `migraties/1246-klant-document-html.sql:4`, `migraties/1275-reisbudget-verslag-web.sql:13`), `klant_document_versie` (`migraties/1275-reisbudget-verslag-web.sql:14`), `audit_event`.
- **Toets:** `klanten/toets.mjs:461-480`, `klanten/toets-documenten.mjs:59` (`schoneHtml`).
- **Zekerheid:** `[gecontroleerd]`. `maakPdf` staat in `factuur_pdf.mjs` (module Facturen); niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkklant/:id/documenthtml'`, `schoneHtml`, `magBewerken` | `klanten/team.mjs:275`, `klanten/team.mjs:35`, `klanten/team.mjs:32` |
