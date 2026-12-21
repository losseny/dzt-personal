# Care: gegevens

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `care_contract` | Eén contract: klant, project, omschrijving, periode, bedrag per periode, inbegrepen minuten, van, tot, maker, `row_version`; contactnaam en contactadres, einde proef, verloopdatum certificaat; vaste techneut en aanspreekvorm; factuurklant; rapport per 1 of 3 maanden | `migraties/023-care-contracten.sql:5`; kolommen in `migraties/1134-care-reis.sql:7-11`, `migraties/1221-care-rapport.sql:9-10`, `migraties/1227-care-factuurklant.sql:4`, `migraties/1310-care-maand-en-mail.sql:9-10`; indexen `migraties/1351-verbeterpunten-indexen-2.sql:8-9` | geschreven door `care.mjs`, `care/rapport.mjs` (techneut en vorm), `sales.mjs:327`, `klantportaal/routes.mjs:526` (`rapport_maanden`), `klantportaal/demo.mjs:95`; gelezen door `care.mjs`, `care/rapport.mjs`, `care/ronde.mjs` en de modules in [koppelingen](koppelingen.md) |
| `care_moment` | Per contract en vaste sleutel één moment van de Care-reis: soort, gepland, stand (`schaduw`, `open`, `klaar`, `fout`), code, ticket, concept, wie het afvinkte | `migraties/1134-care-reis.sql:15-30`; soort `achterschermen` in `migraties/1335-care-onboarding.sql:6-8` | geschreven door `care/ronde.mjs`, `care.mjs:227`, `care/rapport.mjs:615`; gelezen door `care.mjs:208`, `regels/routes.mjs:31-34` |
| `care_rapport` | Eén rapport per contract en periode: stand (`concept`, `gecontroleerd`, `goedgekeurd`), `inhoud` en `bron` als JSON, stand van de tekst (`wacht`, `klaar`, `geen`) met pogingen, wie controleerde, goedgekeurd op, document, concept, ticket, `maanden` | `migraties/1221-care-rapport.sql:15-35`; `maanden` en de periodecontrole in `migraties/1310-care-maand-en-mail.sql:13-16` | `care/rapport.mjs`; gelezen door `regels/routes.mjs:33` |
| `care_mail` | Per mail aan de klant: contract, rapport, soort (`welkom`, `rapport`), stand (`bezig`, `geaccepteerd`, `mislukt`, `onbekend`, `schaduw`), korte reden, door wie; nooit adres of tekst | `migraties/1310-care-maand-en-mail.sql:21-34` | `care/rapport.mjs` |
| `factuur`, `factuur_regel` | De conceptfactuur en de termijn- en meerwerkregels; `factuur_regel.care_contract_id` en `care_van` met de unieke reservering | `migraties/011-facturen.sql:22`, `migraties/011-facturen.sql:52`; kolommen `migraties/023-care-contracten.sql:21-23` | geschreven door `care.mjs:241-253`; gelezen door `care.mjs` (module facturen is eigenaar) |
| `project` | `facturatiemodel` wordt `care` | `migraties/001-basis.sql:35` | geschreven door `care.mjs:161`; gelezen door `care.mjs` |
| `uur`, `taak` | Uren tegen de bundel en voor het rapport | `migraties/001-basis.sql:57`, `migraties/001-basis.sql:26` | alleen gelezen (`care.mjs:37-42`, `care/rapport.mjs:178-182`) |
| `klant` | Naam, taal, `btw_behandeling`, `demo` | `migraties/001-basis.sql:16` | alleen gelezen |
| `offerte` | De laatste offerte van het project voor het doorloopmenu, met de PDF | `migraties/001-basis.sql:107` | alleen gelezen (`care.mjs:112-113`) |
| `werkitem` | Tickets van de klant voor het rapport; tickets van de reis en van het rapport | `migraties/1020-werk.sql:32`; bron `care` in `migraties/1134-care-reis.sql:36-37` | gelezen door `care/rapport.mjs:191-198`; geschreven via `maakTicket` (`werk/routes.mjs:94`) |
| `apparaat`, `apparaat_melding` | Storingen per apparaat van de klant | `migraties/1135-storingen.sql:8`, `migraties/1135-storingen.sql:23` | alleen gelezen (`care/rapport.mjs:202-204`) |
| `klant_document` | De goedgekeurde PDF met HTML, soort `rapport`, bron `care` | `migraties/1021-klant-document.sql:7`; bron `care` in `migraties/1221-care-rapport.sql:38-39` | geschreven door `care/rapport.mjs:611-612` |
| `klant_toegang` | Of het contactadres een klantaccount voor die klant heeft | `migraties/1189-klantportaal.sql:21` | gelezen door `care/rapport.mjs:535-536` |
| `mail_drafts` | Het mailvoorstel van de reis, `voorstel = 'care'`, `body_html` | `migraties/106-mail-concepten.sql:22`; `migraties/1134-care-reis.sql:33-34`; `migraties/1335-care-onboarding.sql:12` | geschreven door `care/ronde.mjs:76-83` (via `maakConcepten` en direct) |
| `app_users`, `mailboxes`, `mailbox_grants` | De mailbox van de eigenaar voor de voorstellen | `migraties/101-mail-basis.sql:1`, `migraties/101-mail-basis.sql:5`, `migraties/101-mail-basis.sql:11` | gelezen door `care/ronde.mjs:70-71` |
| `gebruiker`, `rol_permissie` | Techneut, team, eigenaar | `migraties/001-basis.sql:5`, `migraties/003-identiteit-en-rechten.sql:7` | alleen gelezen |
| `feature_flag` | De flags van [flags en instellingen](flags-en-instellingen.md) | `migraties/006-koppelingen-en-flags.sql:3` | via `vlag` (`hulp.mjs`) |
| `audit_event`, `command_receipt` | Audit en de bon per Idempotency-Key | `migraties/004-audit-en-idempotentie.sql:3`, `migraties/004-audit-en-idempotentie.sql:21` | via `audit` en de mutatielaag (`server.mjs:1138-1166`) |

Alle regelnummers van de migraties hierboven zijn in de kopie nagekeken op de regel met `CREATE TABLE`.

## Eenheden en vaste afspraken

- Bedragen in centen; `bedrag_cent` is `numeric(14,0)` zonder btw, per periode (`migraties/023-care-contracten.sql:11`); de API geeft het als tekst (`care.mjs:73`, `care.mjs:125`).
- Tijd in minuten (`inbegrepen_min`, `duur_min`); in het rapport afgerond op halve uren (`care/rapport.mjs:52`).
- Datums als `JJJJ-MM-DD`; "vandaag" is Europe/Amsterdam (`care.mjs:16`, `care/rapport.mjs:35`, `care/ronde.mjs:20`).
- `care_rapport.kwartaal` is de eerste dag van de periode, ook bij een rapport per maand (`migraties/1310-care-maand-en-mail.sql:12`).
- De overstap `UREN_VANAF` is `2026-11-28` (`facturen.mjs:84-87`).
- `care_moment` en `care_rapport` mogen door de rol `dzt_uren` niet gewist worden (`migraties/1134-care-reis.sql:44-46`, `migraties/1221-care-rapport.sql:45-47`).
