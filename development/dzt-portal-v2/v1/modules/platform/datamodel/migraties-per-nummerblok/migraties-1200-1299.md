# Datamodel: migraties 1200 tot en met 1299

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1201-uren-opmerking.sql` | 12 |  |  | 1 |  |  |  | ja |  |
| `1207-chat-noemen.sql` | 21 |  |  | 1 |  |  |  | ja |  |
| `1209-kennis-in-postgres.sql` | 33 | `kennis_versie` | `kennis_item` |  |  |  |  | ja | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `1210-todo.sql` | 25 | `todo` |  |  |  | 1 |  | ja | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `1211-notion-archief.sql` | 43 | `notion_archief`, `notion_archief_bestand` |  |  |  |  |  | ja | [DAT-12](../functionaliteiten/platform/dat-12-externe-koppelingen-en-archief.md) |
| `1213-klant-login.sql` | 28 | `klant_login` | `sessie` |  |  |  |  | ja | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md), [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `1214-klant-herstel-passkey.sql` | 31 | `klant_herstelcode`, `klant_passkey` | `klant_login` |  |  |  |  | ja | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `1215-login-apps.sql` | 34 | `login_app`, `login_app_toegang`, `login_sleutel` |  |  |  |  |  | ja | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `1216-crm.sql` | 27 | `crm_pagina` |  |  |  | 1 |  | ja | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1217-ketens-postgres.sql` | 9 |  |  |  |  | 1 |  | ja |  |
| `1218-triage-bel.sql` | 16 |  |  | 1 | 1 |  |  | ja |  |
| `1219-triage-bel-dennie.sql` | 12 |  |  | 1 |  |  |  | ja |  |
| `1220-projectdoc-plekken.sql` | 28 | `projectdoc_vervanging` | `projectdoc` |  |  |  |  | ja | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1221-care-rapport.sql` | 47 | `care_rapport` | `care_contract`, `klant_document` |  |  | 1 |  | ja | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md), [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1222-mijn-gesprek.sql` | 60 |  | `projectstap`, `projectstap_opmerking`, `werkbericht` | 3 |  |  |  | ja | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1223-checkin.sql` | 61 |  | `feedback` |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1224-noemen-begin.sql` | 11 |  |  | 1 |  |  |  |  |  |
| `1225-webaanvraag.sql` | 30 | `web_aanvraag` | `inbox` |  |  |  |  | ja | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1226-projectdoc-engineering.sql` | 17 | `projectdoc_engineering` |  |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1227-care-factuurklant.sql` | 4 |  | `care_contract` |  |  |  |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `1228-projectdoc-kabel.sql` | 59 |  | `projectdoc_engineering`, `projectdoc_kabel` |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1229-oplevering.sql` | 48 | `oplevering`, `oplevering_punt` | `klant_document` |  |  |  |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md), [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1230-open-kern.sql` | 15 | `open_kern` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `1231-project-uitvoerder.sql` | 3 |  | `project` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1232-webofferte.sql` | 103 | `offerte_web`, `offerte_web_bestand`, `offerte_web_opmerking`, `offerte_web_besluit` |  | 1 | 4 |  |  |  | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `1233-inkoop-label.sql` | 15 |  | `inkoopfactuur` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1234-inkoop-betalen.sql` | 23 | `inkoop_leverancier` | `inkoopfactuur` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1235-inkoop-pdf.sql` | 5 |  | `inkoopfactuur` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1240-klantlogin-mail.sql` | 55 | `klant_mailcode`, `klant_toestel`, `klant_mail` | `klant_login` |  |  | 1 |  | ja | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `1241-projectlog-rapport.sql` | 11 |  | `project_log` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1242-klant-alleen-offertes.sql` | 4 |  | `klant` |  |  |  |  | ja | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1246-klant-document-html.sql` | 4 |  | `klant_document` |  |  |  |  | ja | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1250-bedrijfsgegevens.sql` | 22 | `bedrijf_gegeven` |  |  |  |  |  | ja | [DAT-11](../functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md) |
| `1253-webofferte-upload.sql` | 41 | `offerte_web_upload` |  | 1 | 1 |  |  |  | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `1254-inbox-taak-open.sql` | 38 |  |  | 3 |  |  |  |  |  |
| `1260-ontvangst.sql` | 59 | `ontvangst` | `inbox`, `mail_actie_beleid` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1261-ontvangst-digitaal.sql` | 13 |  | `ontvangst`, `order_inkoop_actie` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1262-projectsoort-tender.sql` | 5 |  | `project` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1270-reiskosten-buitenland.sql` | 66 | `reis`, `reis_boeking` | `declaratie`, `mail_actie_beleid` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1275-reisbudget-verslag-web.sql` | 28 | `klant_document_versie` | `klant_document`, `project` |  |  |  |  |  | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1276-reis-plek-project.sql` | 29 | `reis_plek` | `reis` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `1280-offerte-kans-koppelen.sql` | 30 |  | `dossier_item` | 2 | 1 |  |  | ja | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1281-fase-verhuist-mee.sql` | 8 |  | `projectstap`, `projectvoorstel`, `werkitem` |  |  |  |  | ja | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1282-integrator-per-project.sql` | 10 |  | `klant`, `project` |  |  |  |  | ja | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1283-klantprofiel-en-contacten.sql` | 23 | `klant_contact` | `klant` |  |  | 1 |  | ja | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1284-juridische-naam.sql` | 8 |  | `klant` |  |  |  |  | ja | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1286-meeting-klaar.sql` | 11 | `meeting_klaar` |  |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `1287-offerte-meekijker.sql` | 16 | `offerte_meekijker` | `offerte_web_opmerking` |  |  |  |  |  | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `1288-offerte-html.sql` | 5 |  | `offerte`, `offerte_versie` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1289-oplevering-zonder-handtekening.sql` | 13 |  | `oplevering` |  |  | 1 |  |  | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `1290-oplevering-akkoord.sql` | 73 | `oplevering_uitnodiging`, `oplevering_akkoordcode`, `oplevering_mail`, `oplevering_akkoord` |  | 1 | 1 | 1 |  |  | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `1291-amex-maand.sql` | 30 | `amex_vergoeding` | `amex_transactie`, `geld_regel` |  |  |  |  |  | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `1292-reisuur-tarief.sql` | 11 |  | `project` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1293-werknemers.sql` | 59 | `werknemer_werkplek`, `ai_sessie`, `ai_gebeurtenis` | `inbox` |  |  | 2 |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1294-offerte-hoofdstukken.sql` | 8 |  | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1295-werknemers-link.sql` | 3 |  | `ai_sessie` |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1297-strategie.sql` | 54 | `strategie_adviseur`, `strategie_document`, `strategie_vraag` |  |  |  |  |  |  | [DAT-45](../functionaliteiten/prive/dat-45-strategie.md) |
| `1298-opmerking-foto.sql` | 23 | `opmerking_foto` |  |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1299-offerte-raming.sql` | 3 |  | `offerte` |  |  |  |  | ja | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
