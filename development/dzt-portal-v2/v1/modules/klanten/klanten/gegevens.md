# Klanten: gegevens

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `klant` | De klant: naam, adres, actief, `via_klant_id` (integrator), factuurgegevens, `demo`, `samengevoegd_in`, `profiel` (het profiel in de vorm van Notion) en `crm_url` | `migraties/001-basis.sql:16`; kolommen in `migraties/027-klant-via.sql:4`, `migraties/011-facturen.sql:11`, `migraties/026-klant-taal.sql:3`, `migraties/1013-termijnen-en-verwijderen.sql:9`, `migraties/1189-klantportaal.sql:18`, `migraties/1282-integrator-per-project.sql:9`, `migraties/1283-klantprofiel-en-contacten.sql:6`, `migraties/1284-juridische-naam.sql:5`, `migraties/1334-klant-factuur-email.sql:3` | geschreven door `server.mjs` (`POST` en `PUT /api/klanten`), `klanten/nieuw.mjs`, `klanten/crm-schrijf.mjs`, `klanten/crm-db.mjs`, `werk/dubbel.mjs` (samenvoegen); gelezen door alle bestanden van de module |
| `klant_contact` | Contactpersonen in de vorm van Notion (`props`), met `weg` | `migraties/1283-klantprofiel-en-contacten.sql:7` | `klanten/crm-schrijf.mjs`, `klanten/crm-db.mjs` |
| `crm_pagina` | Pagina's van Klanten, Contacten, Projecten en Contracten in de vorm van Notion, met hun Notion-id, `weg` en `uit_notion` | `migraties/1216-crm.sql:8` | `klanten/crm-db.mjs`, `klanten/crm-schrijf.mjs`; ook de module Ketens |
| `externe_ref` | De koppeling van een klant of project met een pagina (bron `notion`), met methode en wie koppelde | `migraties/006-koppelingen-en-flags.sql:13` | gelezen door `klanten/routes.mjs:85`; geschreven door `klanten/crm-schrijf.mjs:84`, `klanten/crm-db.mjs:98` |
| `klant_document` | Rapporten: klant, project, soort, titel, datum, de PDF, `pdf_sha256`, bron, `zicht`, `html`, `row_version` | `migraties/1021-klant-document.sql:7`; bron uitgebreid in `migraties/1056-verslag.sql:20`, `migraties/1221-care-rapport.sql:39`, `migraties/1229-oplevering.sql:44`, `migraties/1301-pakbon.sql:22`, `migraties/1316-voortgang.sql:37`; `html` in `migraties/1246-klant-document-html.sql:4`; `row_version` in `migraties/1275-reisbudget-verslag-web.sql:13`; `zicht` en trigger in `migraties/1430-klantstand-en-zicht.sql:11-19` | `klanten/documenten.mjs`, `klanten/team.mjs`, `klanten/routes.mjs`, `klanten/reis.mjs`; ook Care, Oplevering, Pakbon, Voortgang, Verslag, Klantportaal en Zoeken |
| `klant_document_versie` | De vorige HTML van een bewerkt rapport, met wie | `migraties/1275-reisbudget-verslag-web.sql:14` | `klanten/team.mjs:291` (schrijven) |
| `klant_signaal` | Wat de eigenaar met een signaal Nieuwe klant? deed: `gemaakt` met de klant of `nee` | `migraties/1395-nieuwe-klant-signaal.sql:6` | `klanten/nieuw.mjs` |
| `notion_archief` | Het hele Notion-archief | `migraties/1211-notion-archief.sql:6` | gelezen door `klanten/crm-db.mjs:67` (alleen de rol eigenaar) |
| `feature_flag` | De flags van [flags en instellingen](flags-en-instellingen.md) | `migraties/006-koppelingen-en-flags.sql:3` | via `vlag`; geschreven door `klanten/crm-db.mjs:144` en `klanten/nieuw-schakelaar.mjs:13` |
| `audit_event` | Audit | `migraties/004-audit-en-idempotentie.sql:3` | via `audit` (`hulp.mjs:19`) |
| `project`, `project_taak`, `taak` | Locaties (projecten) van een klant en hun urentaken | `migraties/001-basis.sql:35`, `migraties/001-basis.sql:47`, `migraties/001-basis.sql:26`; `project.via_klant_id` in `migraties/1282-integrator-per-project.sql:7` | gelezen; `klanten/nieuw.mjs:169-170` schrijft een project met taken |
| `care_contract` | Care-contracten | `migraties/023-care-contracten.sql:5` | alleen gelezen |
| `offerte`, `deal`, `factuur` | Offertes, kansen en facturen | `migraties/001-basis.sql:107`, `migraties/001-basis.sql:91`, `migraties/011-facturen.sql:22` | alleen gelezen |
| `uur` | Uren per project | `migraties/001-basis.sql:57` | alleen gelezen (`klanten/routes.mjs:250`, `klanten/routes.mjs:315-316`) |
| `werkitem`, `werkbericht`, `werk_uur`, `werk_linear_project`, `werk_terugkerend` | Tickets, berichten, uren op tickets, Linear-projecten en terugkerend werk | `migraties/1020-werk.sql:32`, `migraties/1020-werk.sql:69`, `migraties/1020-werk.sql:91`, `migraties/1020-werk.sql:109`, `migraties/1122-werk-terugkerend.sql:9` | gelezen; `klanten/nieuw.mjs:176` schrijft `klant_id` en `project_id` op een ticket |
| `projectstap`, `projectstap_opmerking` | Projecttaken en opmerkingen | `migraties/1046-projectsoort.sql:10`, `migraties/1057-projecttaak-opmerking.sql:5` | alleen gelezen |
| `projectdoc`, `licentie` | Documentatie per project en licenties | `migraties/1138-projectdoc.sql:6`, `migraties/1331-project-auto.sql:33` | alleen gelezen (`klanten/team.mjs:142-144`, `klanten/team.mjs:215-217`) |
| `notitie`, `dossier_item` | Notities en het klantdossier | `migraties/020-notities.sql:5`, `migraties/1007-klantdossier.sql:6` | alleen gelezen (tellingen en de laatste meeting) |
| `oplevering`, `oplevering_punt` | Opleveringen | `migraties/1229-oplevering.sql:11`, `migraties/1229-oplevering.sql:27` | alleen gelezen (`klanten/reis.mjs:65-66`) |
| `mail_messages`, `mail_threads`, `mailboxes`, `mailbox_grants`, `app_users`, `mail_weging`, `mail_koppelregel`, `mail_thread_projects` | Mail en de rechten erop | `migraties/101-mail-basis.sql:31`, `migraties/101-mail-basis.sql:17`, `migraties/101-mail-basis.sql:5`, `migraties/101-mail-basis.sql:11`, `migraties/101-mail-basis.sql:1`, `migraties/113-mail-weging.sql:3`, `migraties/1345-mail-koppelregel.sql:8`, `migraties/107-mail-werk-en-uren.sql:6` | alleen gelezen |
| `inkoopfactuur` | Afzenders van inkoopfacturen | `migraties/1059-inkoopfactuur.sql:6` | alleen gelezen (`klanten/nieuw.mjs:96`) |
| `gebruiker` | Accounts | `migraties/001-basis.sql:5` | alleen gelezen |

## Eenheden en vaste afspraken

- Het profiel en de contactpersonen staan in de vorm van Notion: een object met velden zoals `Klant`, `Domeinen`, `Service Tier` (`klanten/crm-schrijf.mjs:13-30`, `klanten/crm-db.mjs:11`). Een pagina-id is 32 hex, met of zonder streepjes (`klanten/crm-db.mjs:22`, `klanten/crm-db.mjs:35`).
- Bedragen in de antwoorden in centen als tekst (`bedrag_cent::text`, `netto_cent`) (`klanten/routes.mjs:291`, `klanten/routes.mjs:334`); de waarde van een deal en het bedrag van een Notion-project in euro (`app.js:8850`, `app.js:8927`, `app.js:9109`).
- Uren in minuten (`duur_min`) (`klanten/routes.mjs:250`, `klanten/routes.mjs:315`).
- Datums als JJJJ-MM-DD; de dag in de tijdzone Europe/Amsterdam (`klanten/routes.mjs:313`, `klanten/team.mjs:112`). Voor de inkoop doet `klanten/inkoop.mjs` hetzelfde; dat bestand hoort sinds 21 december 2026 bij orders-en-po (zie [gegevens van orders-en-po](../../sales/orders-en-po/gegevens.md)).
- Een rapport: de PDF is maximaal 10485760 bytes (`migraties/1021-klant-document.sql:14`), de HTML maximaal 4194304 bytes (`migraties/1246-klant-document-html.sql:4`).
- Een sleutel van Nieuwe klant? is `domein:<domein>`, `adres:<adres>` of `ticket:<id>`, tot 300 tekens (`migraties/1395-nieuwe-klant-signaal.sql:7`, `klanten/nieuw.mjs:124`).
