# Datamodel: migraties 1100 tot en met 1199

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1105-inbox-breed.sql` | 118 |  | `inbox`, `learning.extra` | 10 | 7 |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md), [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `1110-seizoen-learning.sql` | 36 |  |  |  |  |  |  |  |  |
| `1111-uren-mcp.sql` | 9 |  | `uur` |  |  | 1 |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `1112-mcp-groepen.sql` | 8 |  |  |  |  | 3 |  |  |  |
| `1115-profiel.sql` | 19 | `profiel` |  |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1120-werk-labels.sql` | 27 | `werklabel` |  |  |  |  | 3 |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1121-werk-push.sql` | 23 | `werk_push` | `push_toestel` |  |  | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md), [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `1122-werk-terugkerend.sql` | 36 | `werk_terugkerend` | `werkitem` |  |  | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1125-support-mailbox.sql` | 13 |  | `gmail_connections`, `gmail_oauth_states`, `mailboxes` |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `1126-support-alleen-inname.sql` | 37 | `support_bericht` |  |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1127-werk-intake.sql` | 52 | `werk_mail`, `werk_mail_in`, `werk_ruis` |  |  |  | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1128-werk-antwoord.sql` | 25 | `werk_antwoord` |  |  |  | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1129-shelf.sql` | 11 |  |  |  |  |  |  |  |  |
| `1130-eigen-todo.sql` | 17 | `eigen_todo` |  |  |  |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1131-plank-terug.sql` | 10 |  |  |  |  |  |  |  |  |
| `1132-feedback-vraag.sql` | 10 |  | `feedback` |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1134-care-reis.sql` | 46 | `care_moment` | `care_contract`, `mail_drafts`, `werkitem` |  |  | 1 |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md), [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1135-storingen.sql` | 47 | `apparaat`, `apparaat_melding` | `werkitem` |  |  | 2 |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1136-po.sql` | 37 | `po_order` | `mail_actie_beleid`, `mail_drafts` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md), [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `1137-stagepool.sql` | 68 |  | `werkitem` | 1 | 1 | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1138-projectdoc.sql` | 34 | `projectdoc` |  |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1139-partner.sql` | 20 | `project_partner` | `gebruiker` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1140-triage-hardware.sql` | 13 |  | `apparaat`, `apparaat_melding` |  |  |  |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `1141-content.sql` | 34 | `content_item` |  |  |  | 1 |  |  | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md) |
| `1142-content-vertaling.sql` | 6 |  | `content_item` |  |  |  |  |  | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md) |
| `1143-projectdoc-foto.sql` | 23 | `projectdoc_foto` | `projectdoc` |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1144-projectdoc-modelfoto.sql` | 15 | `projectdoc_modelfoto` |  |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1145-projectdoc-tekening.sql` | 29 | `projectdoc_tekening`, `projectdoc_pin` |  |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1146-projectstap-bespreken.sql` | 5 |  | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1147-projectstap-bespreektekst.sql` | 3 |  | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1148-projectnotitie.sql` | 23 | `projectnotitie` |  |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1149-projectmeeting.sql` | 6 |  | `projectnotitie` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1150-meeting-per-dag.sql` | 6 |  | `notitie`, `projectnotitie` |  |  |  |  |  | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md), [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1151-projectstap-enige-taak.sql` | 72 | `projectstap_relatie` | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1152-deel.sql` | 31 | `deel_toestel`, `deelbericht` | `werkitem` |  |  |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1153-uur-bron-agenda.sql` | 6 |  | `uur` |  |  |  |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `1154-rit-vliegtuig.sql` | 4 |  | `rit` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `1155-uren-reisvraag.sql` | 7 |  |  |  |  | 1 |  |  |  |
| `1156-orders.sql` | 8 |  | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1157-orders-inkoopstatus.sql` | 29 | `order_inkoop_actie` | `mail_actie_beleid` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1158-offerte-harvest-estimate.sql` | 4 |  | `offerte` |  |  |  |  |  | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1160-marketing.sql` | 86 | `marketing_lid`, `marketing_pilaar`, `marketing_post`, `marketing_beeld` | `gebruiker`, `inbox` |  |  | 1 |  |  | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1161-feedback-inbox.sql` | 6 |  | `inbox` |  |  |  |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1162-feedback-besluit.sql` | 9 |  | `feedback` |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1163-marketing-notities.sql` | 4 |  | `marketing_post` |  |  |  |  |  | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md) |
| `1164-projectstap-nummer-wacht-tags.sql` | 40 |  | `projectstap` | 1 | 1 |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1165-projectsoort-levering.sql` | 11 |  | `project` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1166-saleskansen.sql` | 97 | `deal_actie`, `deal_contact`, `deal_notitie`, `deal_historie` | `deal`, `deal_opvolging` |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `1167-saleskans-partner.sql` | 4 |  | `deal` |  |  |  |  |  | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `1168-service-los.sql` | 76 | `werk_updatevraag`, `werk_overdracht`, `werk_overdracht_keuze`, `werk_overdracht_regel` | `inbox`, `werkbericht`, `werkitem` |  |  | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1169-ticket-in-het-kort.sql` | 3 |  | `werkitem` |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1170-ticket-uitleg.sql` | 14 | `werk_uitleg` |  |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1171-payroll.sql` | 8 | `payroll_maand` | `mail_drafts` |  |  |  |  |  | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md), [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `1172-payroll-overzicht.sql` | 12 | `payroll_overzicht` |  |  |  |  |  |  | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `1175-projecttaak-extern.sql` | 12 |  | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1176-payroll-pdf.sql` | 4 |  | `payroll_maand` |  |  |  |  |  | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `1180-projectstap-notion-laatst.sql` | 3 |  | `projectstap` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1185-reisrij.sql` | 29 | `plek` | `rit`, `uur` |  |  | 1 |  |  | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md), [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `1186-overdracht-leider-heropen.sql` | 10 |  | `werk_overdracht_keuze`, `werk_overdracht_regel` |  |  | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1187-rit-doel.sql` | 5 |  | `rit` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `1188-uren-offline.sql` | 8 |  |  |  |  | 1 |  |  |  |
| `1189-klantportaal.sql` | 80 | `klant_toegang`, `projectdoc_kabel`, `zending` | `gebruiker`, `klant`, `werkitem` |  |  | 1 |  |  | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md), [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md), [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1190-mcp-limieten.sql` | 23 | `mcp_limiet` | `projectstap_opmerking` |  |  |  |  | ja | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md), [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1191-documenten.sql` | 50 | `documenten`, `document_kopie` | `project` |  |  |  |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1192-projectlog.sql` | 32 | `project_log` | `project` |  |  |  |  | ja | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1193-offline-ontvangen.sql` | 10 |  | `projectnotitie` |  |  |  |  | ja | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1194-portaal-offline.sql` | 8 |  |  |  |  | 2 |  | ja |  |
| `1195-inbox-weg.sql` | 5 |  | `inbox` |  |  |  |  | ja | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1196-kantoorscherm.sql` | 6 |  | `gebruiker` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1197-projectdoc-toegang.sql` | 6 |  | `projectdoc` |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1199-releases.sql` | 38 | `release`, `release_gezien` | `feedback` |  |  |  |  | ja | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
