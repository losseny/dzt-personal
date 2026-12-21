# Klanten: open vragen

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor Dennie of Losseny

- Staan `crm.postgres` en `crm.klanttabel` in productie aan? Draaiden `--overstap` en `--naar-klant` (`klanten/crm-db.mjs:126-151`)?
- Staat `klant.signaal` aan? `CLAUDE.md:3604` zegt ja; de migratie begint uit (`migraties/1395-nieuwe-klant-signaal.sql:15-18`).
- Hoort het profiel in Command (`#klant/<id>`) nog in gebruik naast de klantkaart in het portaal? De lijst stuurt al door (`app.js:8854`).
- Welke van de twee definities van eindklant is bedoeld: alleen `klant.via_klant_id` of ook `project.via_klant_id` (zie knelpunt 2)?
- Wie mag klantgegevens wijzigen: `deal.schrijven`, `beheer.stamdata` of alleen de eigenaar (zie knelpunt 12)?
- Moeten profielvelden en contactpersonen een invulscherm krijgen, of blijft dat via Claude (`CLAUDE.md:2004`)?
- Mag het team de inhoud van een rapport wijzigen, terwijl de commentaren zeggen dat de PDF ongewijzigd blijft (zie [verschillen](verschillen-documentatie-en-code.md))?

## Buiten de code

- De stand van de flags `werk` en `werk.schrijver` in productie en daarmee of de inkoop nog uit Linear komt.
- Of de Notion-leessleutel nog in gebruik is.
- Hoeveel klanten een gekoppeld profiel hebben en hoeveel sleutels gedeeld zijn; dat zegt hoe vaak mail geen klant krijgt.

## Niet onderzocht

- `werk/dubbel.mjs` buiten `voegKlantenSamen` (`verplaats`, `geenDubbel`), `werk/projecten.mjs` (`projectStanden`), `werk/escalatie.mjs` (`GRENS`, `KORT_SQL`), `mail/koppelregel.mjs` (`klantSleutels`), `koppeling.mjs` buiten `leesNotionBron`, `factuur_pdf.mjs` (`maakPdf`), `klantportaal/routes.mjs` (`webHtml`).
- De blokken van andere modules op de klantkaarten (dossier, Care-reis, Mijn DZT, Nieuwe klus, kansen, mailblok) en `GET /api/klanten/:id/dossier` in `notities.mjs`.
- De volledige toetsbestanden: alleen de kopregels van de blokken zijn gelezen.
- De plannen in `plannen/` waar de commentaren naar verwijzen; die staan buiten de repo.
- `docs/`: er is geen document gevonden met klant of crm in de naam; de inhoud is niet doorzocht.
