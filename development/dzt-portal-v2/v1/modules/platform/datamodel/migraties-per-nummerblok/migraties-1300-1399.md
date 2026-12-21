# Datamodel: migraties 1300 tot en met 1399

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `1300-offerte-html-groter.sql` | 6 |  | `offerte`, `offerte_versie` |  |  |  |  | ja | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `1301-pakbon.sql` | 27 | `pakbon` | `klant_document` |  |  |  |  | ja | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `1310-care-maand-en-mail.sql` | 41 | `care_mail` | `care_contract`, `care_rapport`, `gebruiker` |  |  | 1 |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1311-care-mail-auto.sql` | 5 |  |  |  |  | 1 |  |  |  |
| `1312-stage-route-basis.sql` | 5 |  |  | 1 |  |  |  |  |  |
| `1313-pakbon-getekend.sql` | 9 |  | `pakbon` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1314-inkoop-exact.sql` | 21 | `inkoop_exact` |  |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1315-verkoop-exact.sql` | 11 | `factuur_exact` |  |  |  |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `1316-voortgang.sql` | 40 | `voortgang_rij`, `voortgang_bron` | `klant_document`, `mail_drafts` |  |  | 1 |  | ja | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md), [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md), [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `1317-harvest-facturen.sql` | 29 | `harvest_factuur` |  |  |  |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `1318-harvest-factuur-ruw.sql` | 3 |  | `harvest_factuur` |  |  |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `1319-mijndzt-klopt.sql` | 7 |  | `projectdoc`, `werkitem` |  |  |  |  |  | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1320-offerte-link.sql` | 61 | `offerte_link`, `offerte_link_toestel`, `offerte_link_poging`, `offerte_link_bezoek` | `offerte_web_besluit`, `offerte_web_opmerking` | 1 | 3 |  |  |  | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `1321-declaratie-akkoord.sql` | 38 | `declaratie_bundel` | `declaratie` |  |  |  |  | ja | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `1322-offerte-link-code.sql` | 33 | `offerte_link_code`, `offerte_link_mail` |  |  |  | 1 |  |  | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `1323-hr.sql` | 51 | `hr_medewerker`, `hr_item` |  |  |  |  |  |  | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `1324-offerte-antwoord.sql` | 7 |  | `offerte_web_opmerking` |  |  |  |  |  | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `1325-reiskosten-tab.sql` | 29 | `reis_gepland` | `declaratie` |  |  |  |  |  | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `1326-dashboardkeuze.sql` | 21 | `dashboard_keuze` |  |  |  |  |  |  | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `1327-aanwezig-zelf.sql` | 14 | `aanwezig_zelf` |  |  |  |  |  |  | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| `1328-scope-levering.sql` | 71 | `scope_product`, `scope_wijziging`, `scope_levering`, `scope_import` |  |  |  |  |  |  | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `1329-amex-voorstel.sql` | 11 |  | `amex_transactie` |  |  |  |  |  | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `1330-amex-fleur-mail.sql` | 17 | `amex_fleur_mail` |  |  |  |  |  |  | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `1331-project-auto.sql` | 75 | `project_auto`, `licentie`, `licentie_bericht` | `order_inkoop_actie`, `project` |  |  |  |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md), [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md), [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1333-hr-plus-min.sql` | 9 |  | `hr_item` |  |  |  |  |  | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `1334-klant-factuur-email.sql` | 3 |  | `klant` |  |  |  |  |  | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `1335-care-onboarding.sql` | 12 |  | `care_moment`, `mail_drafts` |  |  |  |  |  | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md), [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `1336-troubleshoot.sql` | 29 | `werk_troubleshoot` |  |  |  |  |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1337-pakbon-taal.sql` | 3 |  | `pakbon` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1338-po-factuurvoorstel.sql` | 11 |  | `po_order` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1339-factuur-annuleer-reden.sql` | 7 |  | `factuur` |  |  |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `1340-mcp-stijl.sql` | 38 | `stijl_document` |  |  |  | 1 |  | ja | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `1342-mcp-groepen-team.sql` | 9 |  |  |  |  | 4 |  |  |  |
| `1344-vraagdzt.sql` | 202 | `vraagdzt_vraag` | `kennis_item`, `kennis_vraag`, `werk_troubleshoot` |  |  |  |  |  | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md), [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md), [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1345-mail-koppelregel.sql` | 31 | `mail_koppelregel` | `mail_actie_beleid`, `mail_thread_projects` |  |  |  |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1346-scherm-delen.sql` | 24 | `scherm_sessie` |  |  |  | 1 |  |  | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1350-verbeterpunten-indexen.sql` | 16 |  |  |  |  |  |  |  |  |
| `1351-verbeterpunten-indexen-2.sql` | 19 |  |  |  |  |  |  |  |  |
| `1352-verbeterpunten-migraties-3.sql` | 9 |  | `ontvangst` |  |  |  |  |  | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `1353-verbeterpunten-doorverwezen.sql` | 6 |  |  |  |  |  |  |  |  |
| `1354-mail-gelezen.sql` | 5 |  |  |  |  | 1 |  |  |  |
| `1355-mail-html.sql` | 3 |  | `mail_messages` |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `1356-mail-zoeken-hele-tekst.sql` | 4 |  |  |  |  |  |  |  |  |
| `1357-support-overig.sql` | 12 |  | `werk_ruis` |  |  |  |  | ja | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1358-mail-projectlog.sql` | 43 | `mail_projectlog`, `mail_projectvoorstel` | `mail_actie_beleid`, `project_log` |  |  |  |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md), [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1359-project-alias-doc-geinstalleerd.sql` | 36 | `mail_projectbijlage` | `documenten`, `mail_actie_beleid`, `project`, `projectdoc` |  |  |  |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md), [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md), [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md), [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `1360-mail-filter.sql` | 16 | `mail_filter` |  |  |  | 1 |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1361-mail-samenvatting.sql` | 18 | `mail_samenvatting` |  |  |  | 1 |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `1370-dev-bord.sql` | 18 |  | `werkitem` |  |  |  |  | ja | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `1375-harvest-betaald-portaal.sql` | 40 | `harvest_exact` | `factuur`, `harvest_factuur` | 2 | 1 |  |  |  | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `1380-teambord-modus.sql` | 24 | `teambord_modus` |  |  |  | 2 |  |  | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `1390-support-escalatie.sql` | 52 | `support_dienst`, `support_escalatie` | `inbox`, `werkitem` | 1 | 1 | 1 |  |  | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md), [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `1391-oplevering-mailvoorstel.sql` | 4 |  | `mail_drafts` |  |  |  |  | ja | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `1395-nieuwe-klant-signaal.sql` | 22 | `klant_signaal` |  |  |  | 2 |  |  | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
