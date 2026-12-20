# Datamodel: rechten van de app-rol per tabel

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Hoe afgeleid:** een telling over alle migraties op volgorde van nummer. Een tabel in het schema `public` begint met lezen, toevoegen, wijzigen en wissen (de standaardrechten uit `migraties/007-rechten-runtime-rol.sql:8-12`); een tabel in een ander schema begint zonder rechten. Daarna zijn alle `GRANT … TO dzt_uren` en `REVOKE … FROM dzt_uren` op tabellen toegepast. Niet meegeteld: rechten op reeksen en functies, `TRUNCATE`, en een `GRANT` die met `EXECUTE format` wordt opgebouwd. De blokken met rechten draaien alleen als de rol `dzt_uren` bestaat. De stand in productie is `[onbekend]`: `migraties/1560-techlead-rechten.sql:2-4` beschrijft dat er in productie rechtstreeks is gewijzigd (daar ging het om rijen in `rol_permissie`).

| Rechten van `dzt_uren` | Aantal tabellen |
|---|---|
| alles (lezen, toevoegen, wijzigen, wissen) | 235 |
| lezen, toevoegen, wijzigen | 87 |
| lezen, toevoegen | 25 |
| lezen | 16 |
| lezen, toevoegen, wissen | 11 |
| lezen, toevoegen, wijzigen van een lijst kolommen | 6 |
| lezen, wijzigen | 2 |
| geen | 2 |
| lezen, wijzigen van een lijst kolommen | 1 |

## Lezen, toevoegen, wijzigen (87)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `amex_fleur_mail` | `migraties/1330-amex-fleur-mail.sql:15`, `migraties/1330-amex-fleur-mail.sql:16` | [DAT-19](../functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| `apparaat` | `migraties/1135-storingen.sql:44`, `migraties/1135-storingen.sql:45` | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `apparaat_melding` | `migraties/1135-storingen.sql:44`, `migraties/1135-storingen.sql:45` | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `care_moment` | `migraties/1134-care-reis.sql:45` | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `care_rapport` | `migraties/1221-care-rapport.sql:46` | [DAT-28](../functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| `deal` | `migraties/1166-saleskansen.sql:96` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `deal_actie` | `migraties/1166-saleskansen.sql:96` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `deelbericht` | `migraties/1152-deel.sql:28`, `migraties/1152-deel.sql:29` | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `document_kopie` | `migraties/1191-documenten.sql:47`, `migraties/1191-documenten.sql:48` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `documenten` | `migraties/1191-documenten.sql:47`, `migraties/1191-documenten.sql:48` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `factuur` | `migraties/011-facturen.sql:108` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `factuur_teller` | `migraties/011-facturen.sql:108` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `finance.instelling` | `migraties/941-financien.sql:81` | [DAT-20](../functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| `finance.poort` | `migraties/941-financien.sql:81` | [DAT-20](../functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| `finance.terugkerend` | `migraties/941-financien.sql:81` | [DAT-20](../functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| `harvest_factuur` | `migraties/1317-harvest-facturen.sql:28` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `hr_item` | `migraties/1323-hr.sql:48`, `migraties/1323-hr.sql:49` | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `hr_medewerker` | `migraties/1323-hr.sql:48`, `migraties/1323-hr.sql:49` | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `klant_login` | `migraties/1213-klant-login.sql:26`, `migraties/1213-klant-login.sql:27` | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `klant_mail` | `migraties/1240-klantlogin-mail.sql:51`, `migraties/1240-klantlogin-mail.sql:53` | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `learning.antwoord` | `migraties/961-learning.sql:183` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.doel` | `migraties/1015-nieuws-doel.sql:60` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.extra` | `migraties/993-learning-extra.sql:35` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.herhaal` | `migraties/961-learning.sql:182` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.inlevering` | `migraties/961-learning.sql:182` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.onboarding` | `migraties/961-learning.sql:182` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.profiel` | `migraties/961-learning.sql:181` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.push_dag` | `migraties/997-learning-push.sql:20` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.stage` | `migraties/1043-learning-stage.sql:19` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.stuk` | `migraties/961-learning.sql:182` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.stukvragen` | `migraties/1001-learning-vragen.sql:29` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.week0` | `migraties/961-learning.sql:182` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `leverancier` | `migraties/1587-leveranciers.sql:82` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `leverancier_contact` | `migraties/1587-leveranciers.sql:82` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `mail_concept_verwijderd` | `migraties/137-mail-concept-verwijderd.sql:32` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_drafts` | `migraties/106-mail-concepten.sql:66` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_filter` | `migraties/1360-mail-filter.sql:14`, `migraties/1360-mail-filter.sql:15` | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `mail_koppelregel` | `migraties/1345-mail-koppelregel.sql:29`, `migraties/1345-mail-koppelregel.sql:30` | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `mail_projectbijlage` | `migraties/1359-project-alias-doc-geinstalleerd.sql:34`, `migraties/1359-project-alias-doc-geinstalleerd.sql:35` | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `mail_projectlog` | `migraties/1358-mail-projectlog.sql:41`, `migraties/1358-mail-projectlog.sql:42` | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `mail_projectvoorstel` | `migraties/1358-mail-projectlog.sql:41`, `migraties/1358-mail-projectlog.sql:42` | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `mail_signatures` | `migraties/106-mail-concepten.sql:66` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_verstuurd` | `migraties/136-mail-verstuur.sql:22` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `marketing_pilaar` | `migraties/1160-marketing.sql:81`, `migraties/1160-marketing.sql:83` | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md) |
| `mcp_limiet` | `migraties/1190-mcp-limieten.sql:21`, `migraties/1190-mcp-limieten.sql:22` | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `offerte_link` | `migraties/1320-offerte-link.sql:60` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_link_bezoek` | `migraties/1320-offerte-link.sql:60` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_link_mail` | `migraties/1322-offerte-link-code.sql:29`, `migraties/1322-offerte-link-code.sql:31` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_link_poging` | `migraties/1320-offerte-link.sql:60` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_versie` | `migraties/007-rechten-runtime-rol.sql:14` | [DAT-23](../functionaliteiten/sales/dat-23-offertes.md) |
| `offerte_web` | `migraties/1232-webofferte.sql:102` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_besluit` | `migraties/1232-webofferte.sql:102` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_bestand` | `migraties/1232-webofferte.sql:102` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_opmerking` | `migraties/1232-webofferte.sql:102` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `offerte_web_upload` | `migraties/1253-webofferte-upload.sql:38`, `migraties/1253-webofferte-upload.sql:40` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `ontvangst` | `migraties/1260-ontvangst.sql:56`, `migraties/1260-ontvangst.sql:57` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `oplevering` | `migraties/1229-oplevering.sql:47` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `oplevering_akkoord` | `migraties/1290-oplevering-akkoord.sql:70`, `migraties/1290-oplevering-akkoord.sql:72` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `oplevering_akkoordcode` | `migraties/1290-oplevering-akkoord.sql:69`, `migraties/1290-oplevering-akkoord.sql:72` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `oplevering_mail` | `migraties/1290-oplevering-akkoord.sql:69`, `migraties/1290-oplevering-akkoord.sql:72` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `oplevering_punt` | `migraties/1229-oplevering.sql:47` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `oplevering_uitnodiging` | `migraties/1290-oplevering-akkoord.sql:69`, `migraties/1290-oplevering-akkoord.sql:72` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `order_inkoop_actie` | `migraties/1157-orders-inkoopstatus.sql:26`, `migraties/1157-orders-inkoopstatus.sql:27` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `personal_groei.rapport` | `migraties/1010-groei-rapport.sql:20` | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `prijsregel` | `migraties/1586-productdatabase.sql:154` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `product` | `migraties/013-producten.sql:38` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `product_rol` | `migraties/1586-productdatabase.sql:154` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `projectdoc_engineering` | `migraties/1226-projectdoc-engineering.sql:15`, `migraties/1226-projectdoc-engineering.sql:16` | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `projectnotitie` | `migraties/1148-projectnotitie.sql:20`, `migraties/1148-projectnotitie.sql:21` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `projectvoorstel` | `migraties/1047-projectvoorstel.sql:26`, `migraties/1047-projectvoorstel.sql:27` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `reis` | `migraties/1270-reiskosten-buitenland.sql:63`, `migraties/1270-reiskosten-buitenland.sql:64` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `reis_boeking` | `migraties/1270-reiskosten-buitenland.sql:63`, `migraties/1270-reiskosten-buitenland.sql:64` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `release_gezien` | `migraties/1199-releases.sql:34`, `migraties/1199-releases.sql:36` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `strategie_vraag` | `migraties/1297-strategie.sql:51`, `migraties/1297-strategie.sql:52` | [DAT-45](../functionaliteiten/prive/dat-45-strategie.md) |
| `support_bericht` | `migraties/1126-support-alleen-inname.sql:35`, `migraties/1126-support-alleen-inname.sql:36` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `verlof` | `migraties/1550-verlof.sql:59`, `migraties/1550-verlof.sql:60` | [DAT-17](../functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| `werk_alias` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:144` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_antwoord` | `migraties/1128-werk-antwoord.sql:22`, `migraties/1128-werk-antwoord.sql:23` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_linear_project` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:142` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_mail_in` | `migraties/1127-werk-intake.sql:48`, `migraties/1127-werk-intake.sql:50` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_spiegel` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:144` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_terugkerend` | `migraties/1122-werk-terugkerend.sql:33`, `migraties/1122-werk-terugkerend.sql:34` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werkbericht` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:144` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werkbijlage` | `migraties/1045-werk-bijlagen.sql:34`, `migraties/1045-werk-bijlagen.sql:35` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werkitem` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:144` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werklabel` | `migraties/1120-werk-labels.sql:24`, `migraties/1120-werk-labels.sql:25` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `zending` | `migraties/1189-klantportaal.sql:76`, `migraties/1189-klantportaal.sql:78` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |

## Lezen, toevoegen (25)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `audit_event` | `migraties/007-rechten-runtime-rol.sql:13` | [DAT-10](../functionaliteiten/platform/dat-10-audit-en-idempotentie.md) |
| `audit_events` | `migraties/105-mail-v1.sql:62` | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `deal_contact` | `migraties/1166-saleskansen.sql:95` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `deal_historie` | `migraties/1166-saleskansen.sql:95` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `deal_notitie` | `migraties/1166-saleskansen.sql:95` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `finance.historie` | `migraties/941-financien.sql:83` | [DAT-20](../functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| `finance.historie_import` | `migraties/941-financien.sql:83` | [DAT-20](../functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| `gespreknotitie` | `migraties/951-scherm.sql:25` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `learning.nieuws` | `migraties/1015-nieuws-doel.sql:57` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.nieuws_gelezen` | `migraties/1015-nieuws-doel.sql:59` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `learning.vraag` | `migraties/961-learning.sql:184` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `login_sleutel` | `migraties/1215-login-apps.sql:30`, `migraties/1215-login-apps.sql:33` | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `mail_afzender_schaduw` | `migraties/1577-mail-zuinig.sql:37`, `migraties/1577-mail-zuinig.sql:38` | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `mail_bak_correcties` | `migraties/110-mail-bakken.sql:47` | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `mail_draft_revisions` | `migraties/106-mail-concepten.sql:65` | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `mail_samenvatting` | `migraties/1361-mail-samenvatting.sql:16`, `migraties/1361-mail-samenvatting.sql:17` | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `opmerking_foto` | `migraties/1298-opmerking-foto.sql:20`, `migraties/1298-opmerking-foto.sql:21` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `personal_groei.leer_vraag` | `migraties/609-groei-leren-vraag.sql:22` | [DAT-44](../functionaliteiten/prive/dat-44-prive-schemas.md) |
| `prijsregel_historie` | `migraties/1586-productdatabase.sql:153` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `product_prijs` | `migraties/013-producten.sql:37` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `projectdoc_vervanging` | `migraties/1220-projectdoc-plekken.sql:25`, `migraties/1220-projectdoc-plekken.sql:26` | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `projectstap_opmerking` | `migraties/1057-projecttaak-opmerking.sql:19`, `migraties/1057-projecttaak-opmerking.sql:20` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `stijl_document` | `migraties/1340-mcp-stijl.sql:31`, `migraties/1340-mcp-stijl.sql:32` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `tarief` | `migraties/009-uren-week.sql:76` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `werk_mail` | `migraties/1127-werk-intake.sql:48`, `migraties/1127-werk-intake.sql:49` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |

## Lezen (16)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `bedrijf_gegeven` | `migraties/1250-bedrijfsgegevens.sql:19`, `migraties/1250-bedrijfsgegevens.sql:21` | [DAT-11](../functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md) |
| `deel_toestel` | `migraties/1152-deel.sql:27` | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `exact_bestemming` | `migraties/801-exact.sql:34` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `feature_flag` | `migraties/007-rechten-runtime-rol.sql:15` | [DAT-11](../functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md) |
| `idee_toestel` | `migraties/971-idee.sql:25` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `locatie_beleid` | `migraties/701-locatie-aanwezig.sql:24` | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| `locatie_toestel` | `migraties/701-locatie-aanwezig.sql:24` | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| `login_app` | `migraties/1215-login-apps.sql:30`, `migraties/1215-login-apps.sql:31` | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `mail_actie_beleid` | `migraties/118-mail-acties.sql:36` | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `release` | `migraties/1199-releases.sql:34`, `migraties/1199-releases.sql:35` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `rinkel_sleutel` | `migraties/1082-rinkel.sql:21`, `migraties/1082-rinkel.sql:22` | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `rol_permissie` | `migraties/007-rechten-runtime-rol.sql:15` | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| `schema_migratie` | `migraties/007-rechten-runtime-rol.sql:15` | [DAT-10](../functionaliteiten/platform/dat-10-audit-en-idempotentie.md) |
| `strategie_adviseur` | `migraties/1297-strategie.sql:49`, `migraties/1297-strategie.sql:50` | [DAT-45](../functionaliteiten/prive/dat-45-strategie.md) |
| `strategie_document` | `migraties/1297-strategie.sql:49`, `migraties/1297-strategie.sql:50` | [DAT-45](../functionaliteiten/prive/dat-45-strategie.md) |
| `werknemer_werkplek` | `migraties/1293-werknemers.sql:55`, `migraties/1293-werknemers.sql:56` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |

## Lezen, toevoegen, wissen (11)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `klant_toegang` | `migraties/1189-klantportaal.sql:76`, `migraties/1189-klantportaal.sql:77` | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `login_app_toegang` | `migraties/1215-login-apps.sql:30`, `migraties/1215-login-apps.sql:32` | [DAT-29](../functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| `marketing_beeld` | `migraties/1160-marketing.sql:81`, `migraties/1160-marketing.sql:82` | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md) |
| `marketing_lid` | `migraties/1160-marketing.sql:81`, `migraties/1160-marketing.sql:82` | [DAT-26](../functionaliteiten/sales/dat-26-marketing-en-content.md) |
| `project_partner` | `migraties/1139-partner.sql:18`, `migraties/1139-partner.sql:19` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `projectdoc_foto` | `migraties/1143-projectdoc-foto.sql:20`, `migraties/1143-projectdoc-foto.sql:21` | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `projectstap_relatie` | `migraties/1151-projectstap-enige-taak.sql:28`, `migraties/1151-projectstap-enige-taak.sql:29` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `projectstap_uur` | `migraties/1520-uren-per-taak.sql:25`, `migraties/1520-uren-per-taak.sql:26` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `werk_uur` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:145` | [DAT-15](../functionaliteiten/uren-en-geld/dat-15-uren.md) |
| `werkbijlage_item` | `migraties/1045-werk-bijlagen.sql:34`, `migraties/1045-werk-bijlagen.sql:36` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werkrelatie` | `migraties/1020-werk.sql:141`, `migraties/1020-werk.sql:145` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |

## Lezen, toevoegen, wijzigen van een lijst kolommen (6)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `board_tip` | `migraties/616-board-tips.sql:27`, `migraties/616-board-tips.sql:28` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `denktank` | `migraties/901-denktank.sql:21`, `migraties/901-denktank.sql:22` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `exact_verzending` | `migraties/801-exact.sql:35`, `migraties/801-exact.sql:36` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `inkooporder` | `migraties/1410-inkooporder.sql:30`, `migraties/1410-inkooporder.sql:32`, `migraties/1410-inkooporder.sql:33` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `pakbon` | `migraties/1301-pakbon.sql:25`, `migraties/1301-pakbon.sql:26`, `migraties/1313-pakbon-getekend.sql:8` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `project_log` | `migraties/1192-projectlog.sql:29`, `migraties/1192-projectlog.sql:30`, `migraties/1241-projectlog-rapport.sql:10`, `migraties/1358-mail-projectlog.sql:40` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |

## Lezen, wijzigen (2)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `neryx_box` | `migraties/1425-neryx-documentatie.sql:38` | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `stem_toestel` | `migraties/1040-stemnotitie.sql:39` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |

## Geen (2)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `notion_archief` | `migraties/1211-notion-archief.sql:41` | [DAT-12](../functionaliteiten/platform/dat-12-externe-koppelingen-en-archief.md) |
| `notion_archief_bestand` | `migraties/1211-notion-archief.sql:41` | [DAT-12](../functionaliteiten/platform/dat-12-externe-koppelingen-en-archief.md) |

## Lezen, wijzigen van een lijst kolommen (1)

| Tabel | Regels met GRANT of REVOKE | Groep |
|---|---|---|
| `eigenaar_slot` | `migraties/1530-eigenaar-slot.sql:45`, `migraties/1530-eigenaar-slot.sql:47` | [DAT-09](../functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |

## Een kortere lijst in de migratie dan er geldt

Bij deze tabellen in `public` geeft de migratie met `GRANT` een lijst rechten zonder de standaardrechten eerst in te trekken. Wat de `GRANT` niet noemt, blijft dan gelden uit de standaardrechten. De kolom Blijft gelden noemt dat verschil. Bij een `GRANT UPDATE (kolommen)` blijft zo UPDATE op de hele tabel staan.

| Tabel | Blijft gelden zonder dat de migratie het noemt | Regels met GRANT of REVOKE | Groep |
|---|---|---|---|
| `aanwezig_zelf` | wijzigen | `migraties/1327-aanwezig-zelf.sql:13` | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| `acquisitie_bewijs` | wissen | `migraties/1065-acquisitie.sql:59` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `acquisitie_feit` | wissen | `migraties/1065-acquisitie.sql:59` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `acquisitie_lead` | wissen | `migraties/1065-acquisitie.sql:59` | [DAT-22](../functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| `advisory` | wissen | `migraties/1435-securitybot.sql:77` | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md) |
| `advisory_treffer` | wissen | `migraties/1435-securitybot.sql:77` | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md) |
| `beveiliging_cursor` | wissen | `migraties/1435-securitybot.sql:77` | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md) |
| `beveiliging_teammail` | wissen | `migraties/1485-securitybot-teammail.sql:26` | [DAT-14](../functionaliteiten/platform/dat-14-beveiliging.md) |
| `board_tip` | lezen, toevoegen | `migraties/616-board-tips.sql:27`, `migraties/616-board-tips.sql:28` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `chat_reactie` | wijzigen | `migraties/1439-chat-slack.sql:19` | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `codex_publicatie` | wissen | `migraties/1506-codex-publicatie.sql:23` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `crm_pagina` | wissen | `migraties/1216-crm.sql:26` | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `dashboard_keuze` | wijzigen | `migraties/1326-dashboardkeuze.sql:20` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `denktank` | lezen, toevoegen | `migraties/901-denktank.sql:21`, `migraties/901-denktank.sql:22` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `exact_verzending` | lezen, toevoegen | `migraties/801-exact.sql:35`, `migraties/801-exact.sql:36` | [DAT-18](../functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| `feedback` | wijzigen, wissen | `migraties/1062-feedback.sql:48`, `migraties/1132-feedback-vraag.sql:9`, `migraties/1162-feedback-besluit.sql:8`, `migraties/1199-releases.sql:37`, `migraties/1223-checkin.sql:16` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `kennis_bijlage` | wijzigen, wissen | `migraties/1415-kennis-bijlagen.sql:27`, `migraties/1415-kennis-bijlagen.sql:28` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `kennis_versie` | wijzigen, wissen | `migraties/1209-kennis-in-postgres.sql:31` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `kennis_vraag` | wijzigen, wissen | `migraties/1009-kennisbank-vraag.sql:16` | [DAT-41](../functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| `klant_contact` | wissen | `migraties/1283-klantprofiel-en-contacten.sql:19` | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `klant_document` | wijzigen | `migraties/1021-klant-document.sql:24`, `migraties/1275-reisbudget-verslag-web.sql:24` | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `klant_document_versie` | wijzigen, wissen | `migraties/1275-reisbudget-verslag-web.sql:26` | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `klant_signaal` | wijzigen, wissen | `migraties/1395-nieuwe-klant-signaal.sql:21` | [DAT-27](../functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| `licentie` | wissen | `migraties/1331-project-auto.sql:72` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `licentie_bericht` | wissen | `migraties/1331-project-auto.sql:74` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `licentie_herinnering` | wijzigen, wissen | `migraties/1470-licenties-overzicht.sql:36` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `licentie_mail` | wissen | `migraties/1495-licentie-mail.sql:18` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `mail_ronde_log` | wissen | `migraties/1405-mail-ronde.sql:21` | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `offerte_meekijker` | wijzigen | `migraties/1287-offerte-meekijker.sql:15` | [DAT-24](../functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| `oplevering_akkoord` | wijzigen | `migraties/1290-oplevering-akkoord.sql:70`, `migraties/1290-oplevering-akkoord.sql:72` | [DAT-33](../functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| `pakbon` | lezen, toevoegen | `migraties/1301-pakbon.sql:25`, `migraties/1301-pakbon.sql:26`, `migraties/1313-pakbon-getekend.sql:8` | [DAT-21](../functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| `profiel` | wissen | `migraties/1115-profiel.sql:18` | [DAT-40](../functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| `project` | lezen, toevoegen, wijzigen, wissen | `migraties/1275-reisbudget-verslag-web.sql:25`, `migraties/1292-reisuur-tarief.sql:6`, `migraties/1325-reiskosten-tab.sql:28`, `migraties/1331-project-auto.sql:71`, `migraties/1359-project-alias-doc-geinstalleerd.sql:11` | [DAT-08](../functionaliteiten/platform/dat-08-stamdata.md) |
| `project_auto` | wissen | `migraties/1331-project-auto.sql:69` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `project_docmap` | wissen | `migraties/1400-project-docmap.sql:13` | [DAT-31](../functionaliteiten/werk/dat-31-projecten.md) |
| `projectdoc_versie` | wijzigen, wissen | `migraties/1420-projectdoc-punten.sql:44` | [DAT-32](../functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| `reis_gepland` | wijzigen | `migraties/1325-reiskosten-tab.sql:26` | [DAT-16](../functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| `scherm_sessie` | wissen | `migraties/1346-scherm-delen.sql:22` | [DAT-38](../functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| `scope_import` | toevoegen, wijzigen, wissen | `migraties/1328-scope-levering.sql:70` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `scope_levering` | toevoegen, wijzigen, wissen | `migraties/1328-scope-levering.sql:70` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `scope_product` | toevoegen, wijzigen, wissen | `migraties/1328-scope-levering.sql:70` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `scope_wijziging` | toevoegen, wijzigen, wissen | `migraties/1328-scope-levering.sql:70` | [DAT-25](../functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| `seizoen` | wissen | `migraties/1086-seizoen.sql:62` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `seizoen_push` | wissen | `migraties/1087-seizoen-push.sql:21` | [DAT-43](../functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `support_escalatie` | wissen | `migraties/1390-support-escalatie.sql:51` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `todo` | wissen | `migraties/1210-todo.sql:24` | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `toegang_verbinding` | wijzigen, wissen | `migraties/1465-toegang-verbinding.sql:18`, `migraties/1465-toegang-verbinding.sql:19` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `vraag` | wijzigen, wissen | `migraties/1016-vraag.sql:24` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `vraagdzt_vraag` | wissen | `migraties/1344-vraagdzt.sql:200` | [DAT-39](../functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| `werk_overdracht` | wissen | `migraties/1168-service-los.sql:72` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_overdracht_regel` | wijzigen, wissen | `migraties/1168-service-los.sql:74` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_push` | wissen | `migraties/1121-werk-push.sql:22` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_troubleshoot` | wissen | `migraties/1336-troubleshoot.sql:27` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_uitleg` | wissen | `migraties/1170-ticket-uitleg.sql:13` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `werk_updatevraag` | wissen | `migraties/1168-service-los.sql:72` | [DAT-30](../functionaliteiten/werk/dat-30-tickets-en-support.md) |
| `wieiswaar_bron` | toevoegen, wijzigen, wissen | `migraties/1480-wie-is-waar.sql:23` | [DAT-42](../functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |

Aantal: 56.
