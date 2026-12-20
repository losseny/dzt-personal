# Tabellen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Tabel: `CREATE TABLE` in `migraties/*.sql` (zonder `migraties/terug/`). Gebruik: `FROM`, `JOIN`, `INTO`, `UPDATE` of `ONLY` in hoofdletters, gevolgd door de tabelnaam, in een `.mjs`-bestand dat geen toets is. Een tabel zonder gebruik kan dus ook anders worden aangesproken (kleine letters, een opgebouwde naam, een view).

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Aantal tabellen: **349**. Later verwijderd (`DROP TABLE`): 1. Hernoemd: 0.

| Tabel | Gemaakt in | Modules die hem gebruiken | Bestanden | Opmerking |
|---|---|---|---|---|
| `aanwezig_zelf` | `1327-aanwezig-zelf.sql` | kantoorscherm | 1 |  |
| `acquisitie_bewijs` | `1065-acquisitie.sql` | acquisitie, scripts | 2 |  |
| `acquisitie_feit` | `1065-acquisitie.sql` | acquisitie, scripts | 2 |  |
| `acquisitie_lead` | `1065-acquisitie.sql` | acquisitie, scripts | 2 |  |
| `advisory` | `1435-securitybot.sql` | beveiliging | 2 |  |
| `advisory_treffer` | `1435-securitybot.sql` | beveiliging, mail | 3 |  |
| `agenda_auto_run` | `010-agenda-per-persoon.sql` | (root) | 1 |  |
| `ai_gebeurtenis` | `1293-werknemers.sql` | werknemers | 1 |  |
| `ai_sessie` | `1293-werknemers.sql` | scripts, werknemers | 2 |  |
| `amex_fleur_mail` | `1330-amex-fleur-mail.sql` | amex | 1 |  |
| `amex_import` | `017-ritten-export-factuur-amex.sql` | (root), amex, scripts | 3 |  |
| `amex_transactie` | `017-ritten-export-factuur-amex.sql` | (root), amex, financien, scripts | 7 |  |
| `amex_vergoeding` | `1291-amex-maand.sql` | amex | 1 |  |
| `app_feedback` | `996-urenapp.sql` |  | 0 | geen gebruik gevonden |
| `app_users` | `101-mail-basis.sql` | (root), care, dag, groei, inkoop, kantoor, klanten, learning, locatie, mail, ontvangst, payroll, po, regels, salesapp, scripts, seizoen, teambord, urenapp, vandaag, verslag, voortgang, werk, zoek | 46 |  |
| `apparaat` | `1135-storingen.sql` | care, klantportaal, scripts, vraagdzt, werk | 10 |  |
| `apparaat_melding` | `1135-storingen.sql` | care, klantportaal, scripts, vraagdzt, werk | 9 |  |
| `audit_event` | `004-audit-en-idempotentie.sql` | (root), groei, inkoop, ketens, klantportaal, learning, oplevering, orders, salesapp, scripts, urenmcp, vandaag, webofferte, werk | 23 |  |
| `audit_events` | `101-mail-basis.sql` | (root), mail | 5 |  |
| `bank_afschrift` | `021-bank-en-geld.sql` | (root), financien | 2 |  |
| `bank_import` | `021-bank-en-geld.sql` | (root), financien, scripts | 3 |  |
| `bank_transactie` | `021-bank-en-geld.sql` | (root), financien, scripts | 4 |  |
| `bedrijf_gegeven` | `1250-bedrijfsgegevens.sql` | bedrijf | 1 |  |
| `beveiliging_cursor` | `1435-securitybot.sql` | beveiliging | 1 |  |
| `beveiliging_dagmail` | `1445-securitybot-melding.sql` | beveiliging | 1 |  |
| `beveiliging_teammail` | `1485-securitybot-teammail.sql` | beveiliging | 2 |  |
| `board_tip` | `616-board-tips.sql` | groei, kantoor, scripts | 3 |  |
| `care_contract` | `023-care-contracten.sql` | (root), beveiliging, care, kantoor, klanten, klantportaal, orders, regels, scripts, werk | 21 |  |
| `care_mail` | `1310-care-maand-en-mail.sql` | care | 1 |  |
| `care_moment` | `1134-care-reis.sql` | (root), care, regels | 4 |  |
| `care_rapport` | `1221-care-rapport.sql` | care, regels | 2 |  |
| `chat_bericht` | `1081-chat.sql` | chat, scripts, teambord | 3 |  |
| `chat_gesprek` | `1081-chat.sql` | chat, scripts, teambord | 3 |  |
| `chat_lid` | `1081-chat.sql` | chat, scripts, teambord | 3 |  |
| `chat_reactie` | `1439-chat-slack.sql` | chat | 1 |  |
| `codex_publicatie` | `1506-codex-publicatie.sql` | codex, scripts | 2 |  |
| `command_receipt` | `004-audit-en-idempotentie.sql` | (root), urenmcp | 3 |  |
| `content_item` | `1141-content.sql` | content | 1 |  |
| `crm_pagina` | `1216-crm.sql` | ketens, klanten | 3 |  |
| `dashboard_keuze` | `1326-dashboardkeuze.sql` | kantoor | 1 |  |
| `deal` | `001-basis.sql` | (root), dag, klanten, salesdb, strategie | 7 |  |
| `deal_actie` | `1166-saleskansen.sql` | opvolgen, salesdb | 3 |  |
| `deal_contact` | `1166-saleskansen.sql` | salesdb | 1 |  |
| `deal_historie` | `1166-saleskansen.sql` | salesdb | 2 |  |
| `deal_notitie` | `1166-saleskansen.sql` | salesdb | 1 |  |
| `deal_opvolging` | `504-opvolgen.sql` | opvolgen, salesdb, scripts | 3 |  |
| `declaratie` | `019-declaraties.sql` | (root), amex, declaraties, payroll | 7 |  |
| `declaratie_bundel` | `1321-declaratie-akkoord.sql` | declaraties | 1 |  |
| `deel_toestel` | `1152-deel.sql` | deel, scripts | 2 |  |
| `deelbericht` | `1152-deel.sql` | deel, scripts | 2 |  |
| `denktank` | `901-denktank.sql` | dag, scripts | 3 |  |
| `document_kopie` | `1191-documenten.sql` | documenten | 1 |  |
| `documenten` | `1191-documenten.sql` | documenten, mail, werk | 4 |  |
| `dossier_item` | `1007-klantdossier.sql` | (root), kantoor, klanten, team, verslag, werk, zoek | 9 |  |
| `dossier_notion` | `1007-klantdossier.sql` | (root) | 1 |  |
| `eigen_todo` | `1130-eigen-todo.sql` | eigentodo | 1 |  |
| `eigenaar_herstelcode` | `1530-eigenaar-slot.sql` | eigenaarslot, scripts | 2 |  |
| `eigenaar_ontgrendeling` | `1530-eigenaar-slot.sql` | eigenaarslot, scripts | 2 |  |
| `eigenaar_passkey` | `1530-eigenaar-slot.sql` | eigenaarslot, scripts | 2 |  |
| `eigenaar_slot` | `1530-eigenaar-slot.sql` | eigenaarslot, scripts | 2 |  |
| `exact_bestemming` | `801-exact.sql` |  | 0 | geen gebruik gevonden |
| `exact_verzending` | `801-exact.sql` |  | 0 | geen gebruik gevonden |
| `externe_bron` | `006-koppelingen-en-flags.sql` | (root), dag, kantoor | 3 |  |
| `externe_ref` | `006-koppelingen-en-flags.sql` | (root), klanten, mail, rinkel, salesdb, scripts, werk | 15 |  |
| `factuur` | `011-facturen.sql` | (root), financien, inkoop, klanten, klantportaal, orders, po, scripts, urenmcp, werk, zoek | 18 |  |
| `factuur_exact` | `1315-verkoop-exact.sql` | (root), inkoop | 2 |  |
| `factuur_mail` | `015-factuur-mail-betaling.sql` | (root), inkoop, orders | 3 |  |
| `factuur_regel` | `011-facturen.sql` | (root), orders, scripts, urenmcp | 11 |  |
| `factuur_teller` | `011-facturen.sql` | (root) | 2 |  |
| `feature_flag` | `006-koppelingen-en-flags.sql` | (root), beveiliging, dag, huisstijl, ketens, klanten, klantportaal, mail, payroll, scripts, teambord, urenmcp, verlof, webofferte, werk, werknemers, wieiswaar | 41 |  |
| `feedback` | `1062-feedback.sql` | hr, kantoor, releases, urenapp | 5 |  |
| `finance` | `941-financien.sql` | financien, salesapp, scripts | 3 |  |
| `gebruiker` | `001-basis.sql` | (root), amex, beveiliging, care, chat, dag, declaraties, groei, hr, huisstijl, inkoop, inkooporder, kantoor, kantoorscherm, ketens, klanten, klantportaal, klus, learning, licentie, locatie, mail, marketing, ontvangst, oplevering, opvolgen, orders, payroll, profiel, regels, rinkel, salesapp, salesdb, scope, scripts, seizoen, team, teambord, urenapp, urenmcp, vandaag, verlof, verslag, voortgang, vraagdzt, webofferte, werk, werknemers, wieiswaar, zoek | 125 |  |
| `gebruiker_uit` | `018-toegang-per-persoon.sql` | (root) | 2 |  |
| `gebruiker_vertrekadres` | `024-vertrekadres.sql` | (root), mail, scripts | 3 |  |
| `geld_categorie` | `022-geld-categorieen.sql` | (root), amex, financien, scripts | 4 |  |
| `geld_regel` | `022-geld-categorieen.sql` | (root), amex | 2 |  |
| `gespreknotitie` | `951-scherm.sql` | scherm | 1 |  |
| `gmail_connections` | `104-mail-gmail.sql` | (root), mail, scripts | 12 |  |
| `gmail_oauth_states` | `104-mail-gmail.sql` | mail | 1 |  |
| `gmail_quarantine` | `104-mail-gmail.sql` | mail | 1 |  |
| `gmail_sync_state` | `104-mail-gmail.sql` | (root), kantoor, mail, scripts | 9 |  |
| `harvest_exact` | `1375-harvest-betaald-portaal.sql` | inkoop | 1 |  |
| `harvest_factuur` | `1317-harvest-facturen.sql` | (root), inkoop, po, scripts | 6 |  |
| `hr_item` | `1323-hr.sql` | hr | 2 |  |
| `hr_medewerker` | `1323-hr.sql` | hr, scripts, verlof | 4 |  |
| `idee_opname` | `971-idee.sql` | idee, scripts | 2 |  |
| `idee_toestel` | `971-idee.sql` | idee, scripts | 2 |  |
| `inbox` | `1080-inbox.sql` | chat, inbox, licentie, scripts, verlof, webaanvraag, werk, werknemers | 9 |  |
| `inkoop_exact` | `1314-inkoop-exact.sql` | inkoop | 2 |  |
| `inkoop_leverancier` | `1234-inkoop-betalen.sql` | inkoop, scripts | 2 |  |
| `inkoopfactuur` | `1059-inkoopfactuur.sql` | financien, inkoop, klanten, mail, regels, scripts | 8 |  |
| `inkooporder` | `1410-inkooporder.sql` | inkooporder | 1 |  |
| `inlog_fout` | `1611-inlog-fouten.sql` | (root), klantportaal | 2 |  |
| `instelling` | `011-facturen.sql` | (root), acquisitie, amex, bedrijf, dag, declaraties, docmap, inkoop, inkooporder, kantoor, learning, mail, offboarding, scripts, vraagdzt, werk | 35 |  |
| `integration_operations` | `103-mail-integraties-bord.sql` |  | 0 | geen gebruik gevonden |
| `kantoor_afgewezen` | `201-kantoor.sql` | kantoor | 2 |  |
| `kantoor_bericht` | `201-kantoor.sql` | kantoor, scripts, vandaag | 6 |  |
| `kantoor_gemeld` | `201-kantoor.sql` | kantoor | 3 |  |
| `kantoor_lead` | `203-kantoor-lead.sql` | acquisitie, financien, kantoor, scripts | 6 |  |
| `kantoor_les` | `202-kantoor-les.sql` | kantoor | 2 |  |
| `kantoor_open` | `201-kantoor.sql` | kantoor | 3 |  |
| `kantoor_recht` | `301-ketens.sql` | kantoor | 2 |  |
| `kantoor_schrijft` | `201-kantoor.sql` | kantoor | 2 |  |
| `kantoor_teller` | `201-kantoor.sql` | kantoor, scripts | 3 |  |
| `kennis_beeld` | `1011-kennis-beeld.sql` | learning, scripts | 3 |  |
| `kennis_bijlage` | `1415-kennis-bijlagen.sql` | learning, scripts | 2 |  |
| `kennis_item` | `1008-kennisbank.sql` | kantoor, klus, learning, scripts, vraagdzt, werk, zoek | 10 |  |
| `kennis_versie` | `1209-kennis-in-postgres.sql` | learning | 1 |  |
| `kennis_vraag` | `1009-kennisbank-vraag.sql` | learning, vraagdzt | 2 |  |
| `keten_mail` | `302-keten-mail.sql` | kantoor, ketens, mail | 5 |  |
| `klant` | `001-basis.sql` | (root), acquisitie, amex, beveiliging, care, dag, deel, docmap, financien, groei, huisstijl, inkoop, inkooporder, kantoor, kantoorscherm, klanten, klantportaal, klus, learning, licentie, mail, ontvangst, oplevering, opvolgen, orders, pakbon, po, regels, rinkel, salesdb, scherm, scope, scripts, stemnotitie, strategie, team, teambord, urenapp, urenmcp, vandaag, verslag, voortgang, vraagdzt, webofferte, werk, wieiswaar, zoek | 115 |  |
| `klant_contact` | `1283-klantprofiel-en-contacten.sql` | (root), klanten, mail, urenmcp, voortgang | 9 |  |
| `klant_document` | `1021-klant-document.sql` | (root), care, klanten, klantportaal, mail, oplevering, pakbon, verslag, voortgang, werk, zoek | 19 |  |
| `klant_document_versie` | `1275-reisbudget-verslag-web.sql` | klanten | 1 |  |
| `klant_herstelcode` | `1214-klant-herstel-passkey.sql` | klantportaal | 1 |  |
| `klant_login` | `1213-klant-login.sql` | klantportaal | 3 |  |
| `klant_mail` | `1240-klantlogin-mail.sql` | klantportaal, scripts | 3 |  |
| `klant_mailcode` | `1240-klantlogin-mail.sql` | klantportaal | 1 |  |
| `klant_passkey` | `1214-klant-herstel-passkey.sql` | klantportaal | 1 |  |
| `klant_signaal` | `1395-nieuwe-klant-signaal.sql` | klanten | 1 |  |
| `klant_toegang` | `1189-klantportaal.sql` | care, klantportaal, webofferte, werk | 9 |  |
| `klant_toestel` | `1240-klantlogin-mail.sql` | klantportaal | 2 |  |
| `learning` | `961-learning.sql` | (root), hr, kantoor, learning, scripts, team | 13 |  |
| `leverancier` | `1587-leveranciers.sql` | (root), kantoor | 2 |  |
| `leverancier_contact` | `1587-leveranciers.sql` | (root), kantoor | 2 |  |
| `licentie` | `1331-project-auto.sql` | klanten, licentie, scripts, werk | 4 |  |
| `licentie_bericht` | `1331-project-auto.sql` | licentie | 1 |  |
| `licentie_herinnering` | `1470-licenties-overzicht.sql` | licentie | 1 |  |
| `licentie_mail` | `1495-licentie-mail.sql` | licentie | 1 |  |
| `linear_stil` | `207-open.sql` | kantoor, vandaag | 2 |  |
| `locatie_aanwezig` | `701-locatie-aanwezig.sql` | kantoorscherm, locatie, scripts | 4 |  |
| `locatie_beleid` | `701-locatie-aanwezig.sql` | kantoorscherm, locatie, scripts | 4 |  |
| `locatie_toestel` | `701-locatie-aanwezig.sql` | locatie, scripts | 2 |  |
| `login_app` | `1215-login-apps.sql` | klantportaal | 2 |  |
| `login_app_toegang` | `1215-login-apps.sql` | klantportaal | 2 |  |
| `login_sleutel` | `1215-login-apps.sql` | klantportaal | 1 |  |
| `mail_actie` | `118-mail-acties.sql` | (root), kantoor, ketens, mail, scripts, vandaag | 14 |  |
| `mail_actie_beleid` | `118-mail-acties.sql` | (root), inkoop, kantoor, ketens, licentie, mail, meldingen, orders, po, scripts | 20 |  |
| `mail_afzender_regels` | `110-mail-bakken.sql` | mail, opvolgen, salesapp | 9 |  |
| `mail_afzender_schaduw` | `1577-mail-zuinig.sql` | mail | 2 |  |
| `mail_archief_ops` | `115-mail-archiveren.sql` | mail | 1 |  |
| `mail_bak` | `110-mail-bakken.sql` | (root), kantoor, mail, scripts, vandaag | 17 |  |
| `mail_bak_correcties` | `110-mail-bakken.sql` | mail, scripts | 4 |  |
| `mail_board_routes` | `103-mail-integraties-bord.sql` | mail | 2 |  |
| `mail_concept_opdracht` | `121-mail-concept-opdracht.sql` | mail, scripts | 6 |  |
| `mail_concept_poging` | `114-mail-ai-concepten.sql` | mail, scripts | 2 |  |
| `mail_concept_schaduw` | `135-mail-concepten-stapel.sql` | mail | 1 |  |
| `mail_concept_verborgen` | `135-mail-concepten-stapel.sql` | mail | 1 |  |
| `mail_concept_verwijderd` | `137-mail-concept-verwijderd.sql` | mail | 1 |  |
| `mail_draft_revisions` | `106-mail-concepten.sql` | (root), mail | 2 |  |
| `mail_drafts` | `106-mail-concepten.sql` | (root), beveiliging, care, dag, kantoor, mail, oplevering, orders, payroll, po, salesapp, scripts, vandaag, verslag, voortgang, zoek | 29 |  |
| `mail_filter` | `1360-mail-filter.sql` | mail | 3 |  |
| `mail_koppelregel` | `1345-mail-koppelregel.sql` | klanten, mail, scripts, werk | 5 |  |
| `mail_messages` | `101-mail-basis.sql` | (root), amex, dag, inkoop, kantoor, ketens, klanten, mail, orders, po, scherm, scripts, vandaag, werk, zoek | 61 |  |
| `mail_planblok_dag` | `129-mail-planblok.sql` | mail, meldingen | 2 |  |
| `mail_projectbijlage` | `1359-project-alias-doc-geinstalleerd.sql` | mail | 1 |  |
| `mail_projectlog` | `1358-mail-projectlog.sql` | mail | 1 |  |
| `mail_projectvoorstel` | `1358-mail-projectlog.sql` | mail | 1 |  |
| `mail_read_receipts` | `105-mail-v1.sql` | (root), mail | 3 |  |
| `mail_read_tokens` | `105-mail-v1.sql` | mail | 1 |  |
| `mail_regel` | `1041-mail-regeltabel.sql` | mail | 2 |  |
| `mail_regel_stand` | `111-mail-regels.sql` | mail, scripts | 6 |  |
| `mail_regel_treffer` | `1041-mail-regeltabel.sql` | mail | 2 |  |
| `mail_ronde_log` | `1405-mail-ronde.sql` | mail | 1 |  |
| `mail_samenvatting` | `1361-mail-samenvatting.sql` | mail | 2 |  |
| `mail_signatures` | `106-mail-concepten.sql` | (root), mail | 2 |  |
| `mail_sync_labels` | `112-mail-folders-sync.sql` | mail | 3 |  |
| `mail_thread_linear` | `107-mail-werk-en-uren.sql` | mail, vandaag, werk | 5 |  |
| `mail_thread_projects` | `107-mail-werk-en-uren.sql` | klanten, mail, werk | 10 |  |
| `mail_threads` | `101-mail-basis.sql` | (root), dag, inkoop, kantoor, ketens, klanten, mail, orders, po, scherm, scripts, vandaag, werk, zoek | 57 |  |
| `mail_time_entries` | `107-mail-werk-en-uren.sql` | mail | 1 |  |
| `mail_verstuurd` | `136-mail-verstuur.sql` | dag, mail | 2 |  |
| `mail_wacht` | `116-mail-gevraagd-wachten.sql` | mail | 1 |  |
| `mail_weging` | `113-mail-weging.sql` | (root), dag, inkoop, kantoor, ketens, klanten, mail, scripts, vandaag, werk, zoek | 42 |  |
| `mail_weging_dag` | `113-mail-weging.sql` | mail, scripts | 8 |  |
| `mail_werkitem` | `122-mail-werkitem.sql` | mail, scripts | 7 |  |
| `mailbox_grants` | `101-mail-basis.sql` | (root), care, dag, inkoop, kantoor, klanten, mail, payroll, po, salesapp, scherm, scripts, vandaag, verslag, voortgang, werk, zoek | 45 |  |
| `mailboxes` | `101-mail-basis.sql` | (root), care, dag, inkoop, kantoor, klanten, mail, payroll, po, salesapp, scripts, vandaag, verslag, voortgang, werk | 51 |  |
| `marketing_beeld` | `1160-marketing.sql` | marketing | 2 |  |
| `marketing_lid` | `1160-marketing.sql` | marketing, scripts | 2 |  |
| `marketing_pilaar` | `1160-marketing.sql` | marketing, scripts | 3 |  |
| `marketing_post` | `1160-marketing.sql` | marketing, scripts | 3 |  |
| `mcp_limiet` | `1190-mcp-limieten.sql` | urenmcp | 1 |  |
| `meeting_klaar` | `1286-meeting-klaar.sql` | dag | 1 |  |
| `neryx_box` | `1425-neryx-documentatie.sql` | neryx, scripts, werk | 3 |  |
| `neryx_waarneming` | `1425-neryx-documentatie.sql` | neryx, scripts, werk | 3 |  |
| `notion_archief` | `1211-notion-archief.sql` | bedrijf, ketens, klanten, notion-archief, scripts | 5 |  |
| `notion_archief_bestand` | `1211-notion-archief.sql` | notion-archief | 1 |  |
| `notitie` | `020-notities.sql` | (root), dag, kantoor, klanten, mail, stemnotitie, vandaag, verslag, werk, wispr, zoek | 19 |  |
| `notitie_mail` | `1006-notitie-verwerken.sql` | (root), verslag | 3 |  |
| `notitie_todo` | `1004-notitie-dynamisch.sql` | (root) | 2 |  |
| `notitie_versie` | `020-notities.sql` | (root), werk | 2 |  |
| `notitie_vraag` | `1004-notitie-dynamisch.sql` | (root), dag | 6 |  |
| `offerte` | `001-basis.sql` | (root), beveiliging, dag, financien, kantoor, ketens, klanten, klantportaal, licentie, mail, ontvangst, oplevering, opvolgen, orders, pakbon, po, regels, salesdb, scherm, scripts, urenmcp, vraagdzt, webofferte, werk, zoek | 50 |  |
| `offerte_inkoop` | `510-offertedossier.sql` | (root), kantoor, mail, orders | 7 |  |
| `offerte_les` | `1000-offerte-review.sql` | (root) | 2 |  |
| `offerte_link` | `1320-offerte-link.sql` | webofferte | 2 |  |
| `offerte_link_bezoek` | `1320-offerte-link.sql` | webofferte | 1 |  |
| `offerte_link_code` | `1322-offerte-link-code.sql` | webofferte | 1 |  |
| `offerte_link_mail` | `1322-offerte-link-code.sql` | webofferte | 1 |  |
| `offerte_link_poging` | `1320-offerte-link.sql` | webofferte | 1 |  |
| `offerte_link_toestel` | `1320-offerte-link.sql` | webofferte | 1 |  |
| `offerte_mail` | `014-offerte-mail.sql` | (root), mail | 3 |  |
| `offerte_meekijker` | `1287-offerte-meekijker.sql` | webofferte | 1 |  |
| `offerte_tekening` | `986-offerte-lang.sql` | (root) | 1 |  |
| `offerte_versie` | `005-offerteversies.sql` | (root), acquisitie, financien, kantoor, klantportaal, orders, salesapp, scripts, webofferte | 13 |  |
| `offerte_web` | `1232-webofferte.sql` | klantportaal, webofferte | 4 |  |
| `offerte_web_besluit` | `1232-webofferte.sql` | webofferte | 1 |  |
| `offerte_web_bestand` | `1232-webofferte.sql` | webofferte | 2 |  |
| `offerte_web_opmerking` | `1232-webofferte.sql` | webofferte | 1 |  |
| `offerte_web_upload` | `1253-webofferte-upload.sql` | webofferte | 1 |  |
| `ontvangst` | `1260-ontvangst.sql` | ontvangst | 1 |  |
| `open_kern` | `1230-open-kern.sql` | (root) | 1 |  |
| `open_rust` | `208-open-rust.sql` | kantoor, vandaag | 3 |  |
| `operations` | `101-mail-basis.sql` | mail | 1 |  |
| `oplevering` | `1229-oplevering.sql` | klanten, klantportaal, oplevering, scripts, werk | 7 |  |
| `oplevering_akkoord` | `1290-oplevering-akkoord.sql` | oplevering | 2 |  |
| `oplevering_akkoordcode` | `1290-oplevering-akkoord.sql` | oplevering | 1 |  |
| `oplevering_mail` | `1290-oplevering-akkoord.sql` | oplevering | 1 |  |
| `oplevering_punt` | `1229-oplevering.sql` | klanten, klantportaal, oplevering | 3 |  |
| `oplevering_uitnodiging` | `1290-oplevering-akkoord.sql` | oplevering | 2 |  |
| `opmerking_foto` | `1298-opmerking-foto.sql` | werk | 3 |  |
| `order_inkoop_actie` | `1157-orders-inkoopstatus.sql` | licentie, orders | 3 |  |
| `outbox` | `101-mail-basis.sql` | mail | 1 |  |
| `pakbon` | `1301-pakbon.sql` | pakbon, regels | 2 |  |
| `payroll_maand` | `1171-payroll.sql` | payroll | 1 |  |
| `payroll_overzicht` | `1172-payroll-overzicht.sql` | payroll | 1 |  |
| `personal_fit` | `502-fit.sql` | fit, scripts | 2 |  |
| `personal_groei` | `605-groei.sql` | groei, kantoor, scripts | 6 |  |
| `personal_verbouwing` | `602-verbouwing.sql` | verbouwing | 1 |  |
| `plek` | `1185-reisrij.sql` | (root), urenapp | 2 |  |
| `po_order` | `1136-po.sql` | (root), mail, orders, po | 5 |  |
| `prijsregel` | `1586-productdatabase.sql` | (root) | 1 |  |
| `prijsregel_historie` | `1586-productdatabase.sql` | (root) | 1 |  |
| `product` | `013-producten.sql` | (root), orders, vraagdzt, werk | 8 |  |
| `product_media` | `981-productmedia.sql` | (root), werk | 3 |  |
| `product_prijs` | `013-producten.sql` | (root), huisstijl, orders | 5 |  |
| `product_rol` | `1586-productdatabase.sql` | (root) | 1 |  |
| `profiel` | `1115-profiel.sql` | profiel, seizoen | 2 |  |
| `project` | `001-basis.sql` | (root), amex, beveiliging, dag, docmap, documenten, eigentodo, huisstijl, inkoop, inkooporder, kantoor, kantoorscherm, klanten, klantportaal, licentie, mail, neryx, ontvangst, oplevering, orders, pakbon, payroll, regels, salesdb, scope, scripts, stemnotitie, strategie, teambord, urenapp, urenmcp, vandaag, verslag, voortgang, vraagdzt, webofferte, werk, zoek | 90 |  |
| `project_auto` | `1331-project-auto.sql` | werk | 1 |  |
| `project_docmap` | `1400-project-docmap.sql` | docmap | 1 |  |
| `project_log` | `1192-projectlog.sql` | mail, oplevering, werk | 6 |  |
| `project_partner` | `1139-partner.sql` | orders, werk | 3 |  |
| `project_taak` | `001-basis.sql` | (root), klanten, scripts, urenapp, werk | 10 |  |
| `projectdoc` | `1138-projectdoc.sql` | (root), beveiliging, kantoorscherm, klanten, klantportaal, licentie, neryx, scripts, urenmcp, werk | 20 |  |
| `projectdoc_engineering` | `1226-projectdoc-engineering.sql` | werk | 1 |  |
| `projectdoc_foto` | `1143-projectdoc-foto.sql` | werk | 1 |  |
| `projectdoc_kabel` | `1189-klantportaal.sql` | klantportaal, vraagdzt, werk | 5 |  |
| `projectdoc_modelfoto` | `1144-projectdoc-modelfoto.sql` | werk | 1 |  |
| `projectdoc_pin` | `1145-projectdoc-tekening.sql` | klantportaal, werk | 4 |  |
| `projectdoc_punt` | `1420-projectdoc-punten.sql` | neryx, scripts, urenmcp, voortgang, werk | 5 |  |
| `projectdoc_software` | `1435-securitybot.sql` | beveiliging, licentie | 2 |  |
| `projectdoc_tekening` | `1145-projectdoc-tekening.sql` | klantportaal, werk | 4 |  |
| `projectdoc_versie` | `1420-projectdoc-punten.sql` | neryx, werk | 2 |  |
| `projectdoc_vervanging` | `1220-projectdoc-plekken.sql` | klantportaal, werk | 2 |  |
| `projectfase` | `1020-werk.sql` | (root), klantportaal, oplevering, orders, scripts, urenmcp, werk | 15 |  |
| `projectnotitie` | `1148-projectnotitie.sql` | (root), werk | 4 |  |
| `projectstap` | `1046-projectsoort.sql` | (root), documenten, eigentodo, hr, inbox, inkooporder, klanten, klantportaal, licentie, mail, ontvangst, oplevering, orders, scripts, urenapp, urenmcp, vandaag, verslag, werk, zoek | 37 |  |
| `projectstap_opmerking` | `1057-projecttaak-opmerking.sql` | inbox, klanten, klantportaal, werk | 6 |  |
| `projectstap_relatie` | `1151-projectstap-enige-taak.sql` | orders, werk | 2 |  |
| `projectstap_uur` | `1520-uren-per-taak.sql` | (root), urenapp, werk | 4 |  |
| `projectstap_weg` | `1055-projecttaken-notion.sql` | scripts, werk | 2 |  |
| `projecttaak_notion` | `1055-projecttaken-notion.sql` | (root), scripts, werk | 3 |  |
| `projectvoorstel` | `1047-projectvoorstel.sql` | werk | 1 |  |
| `push_bericht` | `117-push-vraag.sql` | (root), mail, scripts | 3 |  |
| `push_dag` | `501-meldingen.sql` | fit, meldingen, scripts | 3 |  |
| `push_toestel` | `117-push-vraag.sql` | (root), fit, groei, kantoor, learning, locatie, mail, meldingen, ontvangst, regels, scripts, seizoen, teambord, urenapp, werk | 25 |  |
| `push_urgent` | `511-bundels.sql` | meldingen, scripts | 2 |  |
| `push_vertrek` | `513-push-vertrek.sql` | meldingen, scripts | 2 |  |
| `regel_treffer` | `1042-regels.sql` | regels | 1 |  |
| `reis` | `1270-reiskosten-buitenland.sql` | (root), amex | 3 |  |
| `reis_boeking` | `1270-reiskosten-buitenland.sql` | (root), amex | 2 |  |
| `reis_gepland` | `1325-reiskosten-tab.sql` | (root) | 1 |  |
| `reis_plek` | `1276-reis-plek-project.sql` | (root) | 2 |  |
| `release` | `1199-releases.sql` | kantoor, releases | 3 |  |
| `release_gezien` | `1199-releases.sql` | releases | 1 |  |
| `rinkel_gesprek` | `1082-rinkel.sql` | rinkel, scripts | 2 |  |
| `rinkel_sleutel` | `1082-rinkel.sql` | rinkel, scripts | 2 |  |
| `rit` | `016-ritten.sql` | (root), amex, dag, payroll, urenapp, urenmcp | 11 |  |
| `rit_doorbelasting` | `017-ritten-export-factuur-amex.sql` | (root) | 2 |  |
| `rit_export` | `017-ritten-export-factuur-amex.sql` | (root) | 1 |  |
| `rit_tarief` | `016-ritten.sql` | (root), scripts | 2 |  |
| `rol_permissie` | `003-identiteit-en-rechten.sql` | (root), beveiliging, klantportaal, scripts, verslag, werk | 11 |  |
| `scherm_sessie` | `1346-scherm-delen.sql` | chat | 1 |  |
| `scope_import` | `1328-scope-levering.sql` | scope | 1 |  |
| `scope_levering` | `1328-scope-levering.sql` | scope | 1 |  |
| `scope_product` | `1328-scope-levering.sql` | scope | 1 |  |
| `scope_wijziging` | `1328-scope-levering.sql` | scope | 1 |  |
| `seizoen` | `1086-seizoen.sql` | seizoen | 1 |  |
| `seizoen_push` | `1087-seizoen-push.sql` | seizoen | 1 |  |
| `sessie` | `401-google-login.sql` | (root), klantportaal | 5 |  |
| `stem_notitie` | `1040-stemnotitie.sql` | (root), scripts, stemnotitie | 3 |  |
| `stem_toestel` | `1040-stemnotitie.sql` | scripts, stemnotitie | 3 |  |
| `stijl_document` | `1340-mcp-stijl.sql` | huisstijl | 2 |  |
| `strategie_adviseur` | `1297-strategie.sql` | scripts, strategie | 2 |  |
| `strategie_document` | `1297-strategie.sql` | scripts, strategie | 2 |  |
| `strategie_vraag` | `1297-strategie.sql` | scripts, strategie | 2 |  |
| `support_bericht` | `1126-support-alleen-inname.sql` | mail, werk | 2 |  |
| `support_dienst` | `1390-support-escalatie.sql` | werk | 1 |  |
| `support_escalatie` | `1390-support-escalatie.sql` | werk | 2 |  |
| `taak` | `001-basis.sql` | (root), care, klanten, mail, payroll, scripts, urenapp, werk | 17 |  |
| `tarief` | `009-uren-week.sql` | (root), scripts | 4 |  |
| `teambord_modus` | `1380-teambord-modus.sql` | scripts, teambord, werk | 3 |  |
| `thread_work_links` | `101-mail-basis.sql` | mail | 4 |  |
| `timer` | `009-uren-week.sql` | (root), scripts, teambord, urenapp, werk | 5 |  |
| `todo` | `1210-todo.sql` | locatie, mail, teambord | 4 |  |
| `toegang_verbinding` | `1465-toegang-verbinding.sql` | werk | 1 |  |
| `triage_actie` | `505-triage.sql` | scripts, triage | 3 |  |
| `uren_herinnering_dag` | `998-uren-herinnering.sql` | scripts, urenapp | 2 |  |
| `uur` | `001-basis.sql` | (root), amex, care, hr, kantoor, klanten, mail, payroll, scripts, team, urenapp, urenmcp, vandaag, verlof, werk, wieiswaar | 28 |  |
| `uur_assistent` | `029-uren-assistent.sql` | (root), urenapp | 2 |  |
| `uur_week` | `009-uren-week.sql` | (root), declaraties, hr, payroll, scripts, team | 13 |  |
| `verlof` | `1550-verlof.sql` | scripts, urenapp, verlof | 3 |  |
| `voortgang_bron` | `1316-voortgang.sql` | voortgang | 1 |  |
| `voortgang_rij` | `1316-voortgang.sql` | voortgang | 1 |  |
| `vraag` | `1016-vraag.sql` | kantoor, scripts | 2 |  |
| `vraagdzt_vraag` | `1344-vraagdzt.sql` | vraagdzt | 1 |  |
| `web_aanvraag` | `1225-webaanvraag.sql` | scripts, webaanvraag | 2 |  |
| `web_aanvraag_afgekeurd` | `1613-webaanvraag-afgekeurd.sql` | (root), webaanvraag | 2 |  |
| `werk_alias` | `1020-werk.sql` | (root), kantoor, vraagdzt, werk | 7 |  |
| `werk_antwoord` | `1128-werk-antwoord.sql` | werk | 1 |  |
| `werk_linear_project` | `1020-werk.sql` | klanten, scripts, werk | 4 |  |
| `werk_mail` | `1127-werk-intake.sql` | mail, werk | 3 |  |
| `werk_mail_in` | `1127-werk-intake.sql` | werk | 1 |  |
| `werk_overdracht` | `1168-service-los.sql` | scripts, werk | 3 |  |
| `werk_overdracht_keuze` | `1168-service-los.sql` | werk | 1 |  |
| `werk_overdracht_regel` | `1168-service-los.sql` | werk | 1 |  |
| `werk_push` | `1121-werk-push.sql` | werk | 1 |  |
| `werk_ruis` | `1127-werk-intake.sql` | werk | 2 |  |
| `werk_spiegel` | `1020-werk.sql` | scripts, werk | 3 |  |
| `werk_terugkerend` | `1122-werk-terugkerend.sql` | klanten, klantportaal, werk | 6 |  |
| `werk_troubleshoot` | `1336-troubleshoot.sql` | vraagdzt, werk | 2 |  |
| `werk_uitleg` | `1170-ticket-uitleg.sql` | werk | 1 |  |
| `werk_updatevraag` | `1168-service-los.sql` | werk | 2 |  |
| `werk_uur` | `1020-werk.sql` | (root), klanten, urenapp, werk | 4 |  |
| `werkbericht` | `1020-werk.sql` | inbox, klanten, klantportaal, scripts, webofferte, werk | 15 |  |
| `werkbijlage` | `1045-werk-bijlagen.sql` | scripts, werk | 3 |  |
| `werkbijlage_item` | `1045-werk-bijlagen.sql` | scripts, werk | 3 |  |
| `werkitem` | `1020-werk.sql` | (root), beveiliging, care, deel, documenten, hr, inbox, kantoor, kantoorscherm, klanten, klantportaal, mail, orders, scripts, sectie, seizoen, urenapp, urenmcp, vandaag, vraagdzt, werk, zoek | 47 |  |
| `werklabel` | `1120-werk-labels.sql` | werk | 1 |  |
| `werknemer_werkplek` | `1293-werknemers.sql` | scripts, werknemers | 2 |  |
| `werkrelatie` | `1020-werk.sql` | werk | 2 |  |
| `wieiswaar_bron` | `1480-wie-is-waar.sql` | wieiswaar | 2 |  |
| `wieiswaar_stand` | `1480-wie-is-waar.sql` | wieiswaar | 2 |  |
| `wispr_meeting` | `1050-wispr.sql` | verslag, werk, wispr | 4 |  |
| `work_items` | `101-mail-basis.sql` | mail | 3 |  |
| `zending` | `1189-klantportaal.sql` | klantportaal | 2 |  |

## Gebruik per tabel, met bestanden

- `aanwezig_zelf`: `kantoorscherm/routes.mjs`
- `acquisitie_bewijs`: `acquisitie/routes.mjs`, `scripts/proef.mjs`
- `acquisitie_feit`: `acquisitie/routes.mjs`, `scripts/proef.mjs`
- `acquisitie_lead`: `acquisitie/routes.mjs`, `scripts/proef.mjs`
- `advisory`: `beveiliging/bot.mjs`, `beveiliging/melding.mjs`
- `advisory_treffer`: `beveiliging/bot.mjs`, `beveiliging/melding.mjs`, `mail/stapel.mjs`
- `agenda_auto_run`: `uren.mjs`
- `ai_gebeurtenis`: `werknemers/routes.mjs`
- `ai_sessie`: `scripts/werknemers.mjs`, `werknemers/routes.mjs`
- `amex_fleur_mail`: `amex/fleurmail.mjs`
- `amex_import`: `amex/amex.mjs`, `ritten.mjs`, `scripts/proef.mjs`
- `amex_transactie`: `amex/amex.mjs`, `amex/fleurmail.mjs`, `bank.mjs`, `financien/routes.mjs`, `reiskosten.mjs`, `ritten.mjs`, `scripts/proef.mjs`
- `amex_vergoeding`: `amex/amex.mjs`
- `app_users`: `care/ronde.mjs`, `dag/routes.mjs`, `dag/voorbereiding.mjs`, `gmail.mjs`, `groei/rapport.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `kantoor/bronnen.mjs`, `kantoor/dossier.mjs`, `klanten/routes.mjs`, `learning/push.mjs`, `learning/routes.mjs`, `locatie/herinnering.mjs`, `mail/concept-opdracht.mjs`, `mail/concepten-ai.mjs`, `mail/notion-todo.mjs`, `mail/offertewijziging.mjs`, `mail/planblok.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/routes.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/werklijst.mjs`, `notitie-dossier.mjs`, `ontvangst/ontvangst.mjs`, `payroll/payroll.mjs`, `po/po.mjs`, `push.mjs`, `regels/routes.mjs`, `reiskosten.mjs`, `salesapp/routes.mjs`, `scripts/proef.mjs`, `seizoen/push.mjs`, `teambord/routes.mjs`, `uren.mjs`, `urenapp/herinnering.mjs`, `urenapp/routes.mjs`, `vandaag/open.mjs`, `verslag/verslag.mjs`, `voortgang/routes.mjs`, `werk/escalatie.mjs`, `werk/projecten.mjs`, `werk/push.mjs`, `werk/routes.mjs`, `zoek/zoek.mjs`
- `apparaat`: `care/rapport.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `scripts/proef.mjs`, `scripts/werk.mjs`, `vraagdzt/vraag.mjs`, `werk/projectdoc.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`, `werk/storing.mjs`
- `apparaat_melding`: `care/rapport.mjs`, `klantportaal/routes.mjs`, `scripts/proef.mjs`, `scripts/werk.mjs`, `vraagdzt/vraag.mjs`, `werk/projectdoc.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`, `werk/storing.mjs`
- `audit_event`: `groei/rapport.mjs`, `harvest.mjs`, `hulp.mjs`, `inkoop/inkoop.mjs`, `ketens/mailsync.mjs`, `klantportaal/routes.mjs`, `learning/kennis-aanpassen.mjs`, `learning/kennis.mjs`, `oplevering/akkoord.mjs`, `orders/inkooptaken.mjs`, `orders/orders.mjs`, `sales.mjs`, `salesapp/routes.mjs`, `scripts/ketens.mjs`, `server.mjs`, `urenmcp/mcp.mjs`, `vandaag/open.mjs`, `vandaag/overzicht.mjs`, `webofferte/webofferte.mjs`, `werk/projecten.mjs`, `werk/projecttaken.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`
- `audit_events`: `gmail.mjs`, `mail/concepten.mjs`, `mail/domain.mjs`, `mail/gmail/index.mjs`, `mail/routes.mjs`
- `bank_afschrift`: `bank.mjs`, `financien/routes.mjs`
- `bank_import`: `bank.mjs`, `financien/routes.mjs`, `scripts/proef.mjs`
- `bank_transactie`: `bank.mjs`, `facturen.mjs`, `financien/routes.mjs`, `scripts/proef.mjs`
- `bedrijf_gegeven`: `bedrijf/bedrijf.mjs`
- `beveiliging_cursor`: `beveiliging/bot.mjs`
- `beveiliging_dagmail`: `beveiliging/melding.mjs`
- `beveiliging_teammail`: `beveiliging/bot.mjs`, `beveiliging/melding.mjs`
- `board_tip`: `groei/rapport.mjs`, `kantoor/tips.mjs`, `scripts/proef.mjs`
- `care_contract`: `beveiliging/bot.mjs`, `care.mjs`, `care/rapport.mjs`, `care/ronde.mjs`, `facturen.mjs`, `kantoor/tips.mjs`, `klanten/reis.mjs`, `klanten/routes.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `orders/orders.mjs`, `overstap.mjs`, `regels/routes.mjs`, `sales.mjs`, `scripts/proef.mjs`, `server.mjs`, `werk/escalatie.mjs`, `werk/kern.mjs`, `werk/routes.mjs`, `werk/terugkerend.mjs`
- `care_mail`: `care/rapport.mjs`
- `care_moment`: `care.mjs`, `care/rapport.mjs`, `care/ronde.mjs`, `regels/routes.mjs`
- `care_rapport`: `care/rapport.mjs`, `regels/routes.mjs`
- `chat_bericht`: `chat/routes.mjs`, `scripts/proef.mjs`, `teambord/routes.mjs`
- `chat_gesprek`: `chat/routes.mjs`, `scripts/proef.mjs`, `teambord/routes.mjs`
- `chat_lid`: `chat/routes.mjs`, `scripts/proef.mjs`, `teambord/routes.mjs`
- `chat_reactie`: `chat/routes.mjs`
- `codex_publicatie`: `codex/publicatie.mjs`, `scripts/codex.mjs`
- `command_receipt`: `achtergrond.mjs`, `server.mjs`, `urenmcp/mcp.mjs`
- `content_item`: `content/routes.mjs`
- `crm_pagina`: `ketens/ketens-db.mjs`, `klanten/crm-db.mjs`, `klanten/crm-schrijf.mjs`
- `dashboard_keuze`: `kantoor/dashboardkeuze.mjs`
- `deal`: `dag/voorbereiding.mjs`, `klanten/reis.mjs`, `koppeling.mjs`, `sales.mjs`, `salesdb/import.mjs`, `salesdb/kansen.mjs`, `strategie/routes.mjs`
- `deal_actie`: `opvolgen/routes.mjs`, `salesdb/import.mjs`, `salesdb/kansen.mjs`
- `deal_contact`: `salesdb/kansen.mjs`
- `deal_historie`: `salesdb/import.mjs`, `salesdb/kansen.mjs`
- `deal_notitie`: `salesdb/kansen.mjs`
- `deal_opvolging`: `opvolgen/routes.mjs`, `salesdb/import.mjs`, `scripts/opvolgen.mjs`
- `declaratie`: `amex/amex.mjs`, `bank.mjs`, `declaraties.mjs`, `declaraties/bundel.mjs`, `payroll/payroll.mjs`, `reiskosten.mjs`, `ritten.mjs`
- `declaratie_bundel`: `declaraties/bundel.mjs`
- `deel_toestel`: `deel/routes.mjs`, `scripts/deel.mjs`
- `deelbericht`: `deel/routes.mjs`, `scripts/deel.mjs`
- `denktank`: `dag/denktank-cli.mjs`, `dag/denktank.mjs`, `scripts/proef.mjs`
- `document_kopie`: `documenten/routes.mjs`
- `documenten`: `documenten/routes.mjs`, `mail/projectbijlage.mjs`, `werk/projecten.mjs`, `werk/projectlog.mjs`
- `dossier_item`: `kantoor/vraag.mjs`, `klanten/reis.mjs`, `notion-notities.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `team/jedag.mjs`, `verslag/verslag.mjs`, `werk/projecten.mjs`, `zoek/zoek.mjs`
- `dossier_notion`: `notitie-dossier.mjs`
- `eigen_todo`: `eigentodo/routes.mjs`
- `eigenaar_herstelcode`: `eigenaarslot/slot.mjs`, `scripts/eigenaar-slot.mjs`
- `eigenaar_ontgrendeling`: `eigenaarslot/slot.mjs`, `scripts/eigenaar-slot.mjs`
- `eigenaar_passkey`: `eigenaarslot/slot.mjs`, `scripts/eigenaar-slot.mjs`
- `eigenaar_slot`: `eigenaarslot/slot.mjs`, `scripts/eigenaar-slot.mjs`
- `externe_bron`: `dag/voorbereiding.mjs`, `kantoor/vraag.mjs`, `koppeling.mjs`
- `externe_ref`: `klanten/crm-db.mjs`, `klanten/crm-schrijf.mjs`, `klanten/routes.mjs`, `koppeling.mjs`, `mail/koppelregel.mjs`, `mail/werk.mjs`, `notion-notities.mjs`, `rinkel/routes.mjs`, `salesdb/import.mjs`, `salesdb/kansen.mjs`, `scripts/proef.mjs`, `werk/dubbel.mjs`, `werk/projecten.mjs`, `werk/projecttaken.mjs`, `werk/spiegel.mjs`
- `factuur`: `bank.mjs`, `care.mjs`, `facturen.mjs`, `financien/routes.mjs`, `harvest.mjs`, `inkoop/exact.mjs`, `klanten/reis.mjs`, `klanten/routes.mjs`, `klantportaal/routes.mjs`, `orders/orders.mjs`, `po/po.mjs`, `sales.mjs`, `scripts/proef.mjs`, `termijnen.mjs`, `urenmcp/mcp.mjs`, `werk/dubbel.mjs`, `werk/projecten.mjs`, `zoek/zoek.mjs`
- `factuur_exact`: `facturen.mjs`, `inkoop/exact.mjs`
- `factuur_mail`: `facturen.mjs`, `inkoop/exact.mjs`, `orders/orders.mjs`
- `factuur_regel`: `care.mjs`, `declaraties.mjs`, `facturen.mjs`, `hulp.mjs`, `orders/orders.mjs`, `reiskosten.mjs`, `ritten.mjs`, `scripts/proef.mjs`, `termijnen.mjs`, `uren.mjs`, `urenmcp/mcp.mjs`
- `factuur_teller`: `facturen.mjs`, `overstap.mjs`
- `feature_flag`: `beveiliging/bot.mjs`, `dag/denktank-cli.mjs`, `huisstijl/stijl-cli.mjs`, `hulp.mjs`, `ketens/ketens-db.mjs`, `klanten/crm-db.mjs`, `klanten/nieuw-schakelaar.mjs`, `klantportaal/proef.mjs`, `mail/mailronde.mjs`, `mail/regeltabel.mjs`, `mail/todo-db.mjs`, `payroll/payroll.mjs`, `scripts/codex.mjs`, `scripts/fit.mjs`, `scripts/groei.mjs`, `scripts/kantoor.mjs`, `scripts/ketens.mjs`, `scripts/klantmail.mjs`, `scripts/learning.mjs`, `scripts/mail.mjs`, `scripts/meldingen.mjs`, `scripts/neryx-box.mjs`, `scripts/opvolgen.mjs`, `scripts/proef.mjs`, `scripts/salesapp.mjs`, `scripts/triage.mjs`, `scripts/uren.mjs`, `scripts/verbouwing.mjs`, `scripts/werk.mjs`, `scripts/werknemers.mjs`, `server.mjs`, `teambord/routes.mjs`, `teambord/schakelaar.mjs`, `urenmcp/mcp.mjs`, `verlof/beheer.mjs`, `webofferte/proef-upload.mjs`, `werk/escalatie-schakelaar.mjs`, `werk/spiegel.mjs`, `werknemers/routes.mjs`, `wieiswaar/beheer.mjs`, `wieiswaar/routes.mjs`
- `feedback`: `hr/cijfers.mjs`, `kantoor/feedback-claude.mjs`, `kantoor/feedback.mjs`, `releases/releases.mjs`, `urenapp/routes.mjs`
- `finance`: `financien/routes.mjs`, `salesapp/routes.mjs`, `scripts/proef.mjs`
- `gebruiker`: `amex/amex.mjs`, `beveiliging/bot.mjs`, `beveiliging/melding.mjs`, `care/rapport.mjs`, `care/ronde.mjs`, `chat/routes.mjs`, `dag/routes.mjs`, `declaraties.mjs`, `declaraties/bundel.mjs`, `facturen.mjs`, `gmail.mjs`, `google-login.mjs`, `groei/rapport.mjs`, `harvest.mjs`, `hr/routes.mjs`, `huisstijl/routes.mjs`, `inkoop/inkoop.mjs`, `inkooporder/inkooporder.mjs`, `kantoor/bronnen.mjs`, `kantoor/dashboardkeuze.mjs`, `kantoor/feedback-claude.mjs`, `kantoor/feedback.mjs`, `kantoor/linear.mjs`, `kantoor/motor.mjs`, `kantoor/vraag.mjs`, `kantoorscherm/routes.mjs`, `ketens/plan.mjs`, `klanten/crm-db.mjs`, `klanten/nieuw.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/klantmail.mjs`, `klantportaal/login-cli.mjs`, `klantportaal/login.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `klus/templates.mjs`, `learning/dagplan.mjs`, `learning/kennis.mjs`, `learning/push.mjs`, `learning/routes.mjs`, `licentie/licentie.mjs`, `locatie/herinnering.mjs`, `mail/acties.mjs`, `mail/concepten-ai.mjs`, `mail/mailronde.mjs`, `mail/notion-todo.mjs`, `mail/planblok.mjs`, `mail/routes.mjs`, `mail/stil.mjs`, `mail/werk.mjs`, `mail/werklijst.mjs`, `marketing/import.mjs`, `marketing/routes.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `ontvangst/ontvangst.mjs`, `oplevering/oplevering.mjs`, `opvolgen/routes.mjs`, `orders/orders.mjs`, `overstap.mjs`, `payroll/payroll.mjs`, `privacyfilter.mjs`, `producten.mjs`, `profiel/routes.mjs`, `push.mjs`, `regels/routes.mjs`, `reiskosten.mjs`, `rinkel/routes.mjs`, `ritten.mjs`, `sales.mjs`, `salesapp/routes.mjs`, `salesdb/import.mjs`, `salesdb/kansen.mjs`, `scope/scope.mjs`, `scripts/harvest-betaald.mjs`, `scripts/learning.mjs`, `scripts/mail.mjs`, `scripts/marketing.mjs`, `scripts/offerte-versie-samenvoegen.mjs`, `scripts/proef.mjs`, `scripts/stemnotitie.mjs`, `scripts/uren.mjs`, `scripts/webaanvraag.mjs`, `scripts/werk.mjs`, `seizoen/push.mjs`, `seizoen/routes.mjs`, `server.mjs`, `team/jedag.mjs`, `teambord/routes.mjs`, `teambord/schakelaar.mjs`, `uren.mjs`, `urenapp/herinnering.mjs`, `urenapp/routes.mjs`, `urenimport.mjs`, `urenmcp/limieten.mjs`, `vandaag/doorzet.mjs`, `vandaag/wie.mjs`, `verlof/routes.mjs`, `verslag/verslag.mjs`, `voortgang/routes.mjs`, `vraagdzt/vraag.mjs`, `webofferte/proef-upload.mjs`, `webofferte/webofferte.mjs`, `werk/escalatie.mjs`, `werk/kern.mjs`, `werk/lezers.mjs`, `werk/overleg.mjs`, `werk/partner.mjs`, `werk/projectauto.mjs`, `werk/projectdoc.mjs`, `werk/projecten.mjs`, `werk/projectlog.mjs`, `werk/projectnotitie.mjs`, `werk/projecttaken.mjs`, `werk/routes.mjs`, `werk/signalen.mjs`, `werk/spiegel.mjs`, `werk/stagepool.mjs`, `werk/storing.mjs`, `werk/troubleshoot.mjs`, `werknemers/routes.mjs`, `wieiswaar/beheer.mjs`, `wieiswaar/routes.mjs`, `zoek/zoek.mjs`
- `gebruiker_uit`: `server.mjs`, `uren.mjs`
- `gebruiker_vertrekadres`: `mail/planblok.mjs`, `scripts/proef.mjs`, `vertrekadres.mjs`
- `geld_categorie`: `amex/amex.mjs`, `bank.mjs`, `financien/routes.mjs`, `scripts/proef.mjs`
- `geld_regel`: `amex/amex.mjs`, `bank.mjs`
- `gespreknotitie`: `scherm/routes.mjs`
- `gmail_connections`: `herstelproef.mjs`, `mail/concepten-ai.mjs`, `mail/gmail-dienst.mjs`, `mail/gmail/index.mjs`, `mail/projectbijlage.mjs`, `mail/routes.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `scripts/mail-tekstherstel.mjs`, `scripts/mail.mjs`, `server.mjs`
- `gmail_oauth_states`: `mail/gmail/index.mjs`
- `gmail_quarantine`: `mail/gmail/index.mjs`
- `gmail_sync_state`: `kantoor/bronnen.mjs`, `mail/gmail-dienst.mjs`, `mail/gmail/index.mjs`, `mail/routes.mjs`, `mail/stil.mjs`, `mail/verzonden.mjs`, `mail/werklijst.mjs`, `scripts/mail.mjs`, `server.mjs`
- `harvest_exact`: `inkoop/exact.mjs`
- `harvest_factuur`: `facturen.mjs`, `harvest.mjs`, `inkoop/exact.mjs`, `overstap.mjs`, `po/po.mjs`, `scripts/proef.mjs`
- `hr_item`: `hr/cijfers.mjs`, `hr/routes.mjs`
- `hr_medewerker`: `hr/routes.mjs`, `scripts/proef.mjs`, `verlof/beheer.mjs`, `verlof/routes.mjs`
- `idee_opname`: `idee/routes.mjs`, `scripts/idee.mjs`
- `idee_toestel`: `idee/routes.mjs`, `scripts/idee.mjs`
- `inbox`: `chat/routes.mjs`, `inbox/routes.mjs`, `licentie/licentie.mjs`, `scripts/rinkel.mjs`, `verlof/routes.mjs`, `webaanvraag/aanvraag.mjs`, `werk/escalatie.mjs`, `werk/push.mjs`, `werknemers/routes.mjs`
- `inkoop_exact`: `inkoop/exact.mjs`, `inkoop/inkoop.mjs`
- `inkoop_leverancier`: `inkoop/inkoop.mjs`, `scripts/proef.mjs`
- `inkoopfactuur`: `financien/routes.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `klanten/nieuw.mjs`, `mail/koppelregel.mjs`, `regels/routes.mjs`, `scripts/inkoop.mjs`, `scripts/proef.mjs`
- `inkooporder`: `inkooporder/inkooporder.mjs`
- `inlog_fout`: `achtergrond.mjs`, `klantportaal/inlogfout.mjs`
- `instelling`: `achtergrond.mjs`, `acquisitie/routes.mjs`, `ai-route.mjs`, `amex/amex.mjs`, `amex/fleurmail.mjs`, `bedrijf/bedrijf.mjs`, `dag/routes.mjs`, `declaraties.mjs`, `declaraties/bundel.mjs`, `docmap/docmap.mjs`, `facturen.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `inkooporder/inkooporder.mjs`, `kantoor/feedback-claude.mjs`, `kantoor/leads.mjs`, `kantoor/motor.mjs`, `kantoor/tips.mjs`, `kantoor/vraag.mjs`, `learning/stof.mjs`, `mail/concepten-ai.mjs`, `notion-notities.mjs`, `notitie-ai.mjs`, `offboarding/routes.mjs`, `overstap.mjs`, `privacyfilter.mjs`, `reiskosten.mjs`, `scripts/kantoor.mjs`, `scripts/proef.mjs`, `scripts/vraag.mjs`, `server.mjs`, `vertrekadres.mjs`, `vraagdzt/vraag.mjs`, `werk/projectauto.mjs`, `werk/troubleshoot.mjs`
- `kantoor_afgewezen`: `kantoor/bronnen.mjs`, `kantoor/routes.mjs`
- `kantoor_bericht`: `kantoor/motor.mjs`, `kantoor/routes.mjs`, `scripts/kantoor-bericht.mjs`, `scripts/kantoor-leads.mjs`, `scripts/proef.mjs`, `vandaag/wie.mjs`
- `kantoor_gemeld`: `kantoor/bronnen.mjs`, `kantoor/motor.mjs`, `kantoor/routes.mjs`
- `kantoor_lead`: `acquisitie/routes.mjs`, `financien/routes.mjs`, `kantoor/bronnen.mjs`, `kantoor/leads.mjs`, `scripts/kantoor-leads.mjs`, `scripts/proef.mjs`
- `kantoor_les`: `kantoor/motor.mjs`, `kantoor/routes.mjs`
- `kantoor_open`: `kantoor/dossier.mjs`, `kantoor/motor.mjs`, `kantoor/routes.mjs`
- `kantoor_recht`: `kantoor/motor.mjs`, `kantoor/routes.mjs`
- `kantoor_schrijft`: `kantoor/motor.mjs`, `kantoor/routes.mjs`
- `kantoor_teller`: `kantoor/motor.mjs`, `kantoor/routes.mjs`, `scripts/kantoor.mjs`
- `kennis_beeld`: `learning/kennis-aanpassen.mjs`, `learning/kennis.mjs`, `scripts/proef.mjs`
- `kennis_bijlage`: `learning/kennis.mjs`, `scripts/proef.mjs`
- `kennis_item`: `kantoor/vraag.mjs`, `klus/templates.mjs`, `learning/kennis-aanpassen.mjs`, `learning/kennis.mjs`, `scripts/proef.mjs`, `vraagdzt/vraag.mjs`, `werk/projecten.mjs`, `werk/support.mjs`, `werk/troubleshoot.mjs`, `zoek/zoek.mjs`
- `kennis_versie`: `learning/kennis.mjs`
- `kennis_vraag`: `learning/kennis.mjs`, `vraagdzt/vraag.mjs`
- `keten_mail`: `kantoor/bronnen.mjs`, `ketens/routes.mjs`, `mail/acties.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`
- `klant`: `acquisitie/routes.mjs`, `amex/amex.mjs`, `bank.mjs`, `beveiliging/bot.mjs`, `beveiliging/melding.mjs`, `care.mjs`, `care/rapport.mjs`, `care/ronde.mjs`, `dag/denktank.mjs`, `dag/routes.mjs`, `declaraties.mjs`, `deel/routes.mjs`, `docmap/docmap.mjs`, `facturen.mjs`, `financien/routes.mjs`, `groei/leren.mjs`, `groei/rapport.mjs`, `harvest.mjs`, `huisstijl/routes.mjs`, `hulp.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `inkooporder/inkooporder.mjs`, `kantoor/dossier.mjs`, `kantoor/leads.mjs`, `kantoor/motor.mjs`, `kantoor/offerte-binnen.mjs`, `kantoor/tips.mjs`, `kantoor/vraag.mjs`, `kantoorscherm/routes.mjs`, `klanten/crm-db.mjs`, `klanten/crm-schrijf.mjs`, `klanten/documenten.mjs`, `klanten/nieuw.mjs`, `klanten/routes.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/login.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `klus/templates.mjs`, `koppeling.mjs`, `learning/routes.mjs`, `learning/stof.mjs`, `licentie/licentie.mjs`, `mail/concepten-ai.mjs`, `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `mail/naar-gmail.mjs`, `mail/projectvoorstel.mjs`, `mail/routes.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/werk.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `ontvangst/ontvangst.mjs`, `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs`, `opvolgen/routes.mjs`, `orders/orders.mjs`, `overstap.mjs`, `pakbon/pakbon.mjs`, `po/po.mjs`, `privacyfilter.mjs`, `regels/routes.mjs`, `reiskosten.mjs`, `rinkel/routes.mjs`, `ritnalopen.mjs`, `ritten.mjs`, `sales.mjs`, `salesdb/import.mjs`, `salesdb/kansen.mjs`, `scherm/routes.mjs`, `scope/scope.mjs`, `scripts/intake-droogloop.mjs`, `scripts/learning.mjs`, `scripts/oplevering.mjs`, `scripts/proef.mjs`, `scripts/werk.mjs`, `server.mjs`, `stemnotitie/routes.mjs`, `strategie/routes.mjs`, `team/jedag.mjs`, `teambord/routes.mjs`, `termijnen.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `urenimport.mjs`, `urenmcp/mcp.mjs`, `vandaag/wie.mjs`, `verslag/verslag.mjs`, `verslag/webversie.mjs`, `voortgang/routes.mjs`, `vraagdzt/vraag.mjs`, `webofferte/proef-upload.mjs`, `webofferte/webofferte.mjs`, `werk/dubbel.mjs`, `werk/escalatie.mjs`, `werk/kern.mjs`, `werk/overleg.mjs`, `werk/projectauto.mjs`, `werk/projectdoc.mjs`, `werk/projecten.mjs`, `werk/projectnotitie.mjs`, `werk/projecttaken.mjs`, `werk/routes.mjs`, `werk/signalen.mjs`, `werk/spiegel.mjs`, `werk/storing.mjs`, `werk/terugkerend.mjs`, `werk/troubleshoot.mjs`, `wieiswaar/routes.mjs`, `zoek/zoek.mjs`
- `klant_contact`: `facturen.mjs`, `klanten/crm-db.mjs`, `klanten/crm-schrijf.mjs`, `mail/adrescheck.mjs`, `mail/stil.mjs`, `privacyfilter.mjs`, `producten.mjs`, `urenmcp/mcp.mjs`, `voortgang/routes.mjs`
- `klant_document`: `care/rapport.mjs`, `klanten/documenten.mjs`, `klanten/reis.mjs`, `klanten/routes.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `mail/naar-gmail.mjs`, `mail/routes.mjs`, `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs`, `pakbon/pakbon.mjs`, `verslag/verslag.mjs`, `verslag/webversie.mjs`, `voorbereiding.mjs`, `voortgang/routes.mjs`, `werk/projecten.mjs`, `zoek/zoek.mjs`
- `klant_document_versie`: `klanten/team.mjs`
- `klant_herstelcode`: `klantportaal/login.mjs`
- `klant_login`: `klantportaal/login-cli.mjs`, `klantportaal/login.mjs`, `klantportaal/routes.mjs`
- `klant_mail`: `klantportaal/klantmail.mjs`, `klantportaal/login.mjs`, `scripts/klantmail.mjs`
- `klant_mailcode`: `klantportaal/login.mjs`
- `klant_passkey`: `klantportaal/login.mjs`
- `klant_signaal`: `klanten/nieuw.mjs`
- `klant_toegang`: `care/rapport.mjs`, `klantportaal/klantmail.mjs`, `klantportaal/login.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `webofferte/webofferte.mjs`, `werk/dubbel.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`
- `klant_toestel`: `klantportaal/login.mjs`, `klantportaal/routes.mjs`
- `learning`: `hr/cijfers.mjs`, `kantoor/vraag.mjs`, `learning/dagplan.mjs`, `learning/kennis-aanpassen.mjs`, `learning/kennis.mjs`, `learning/push.mjs`, `learning/routes.mjs`, `learning/stof.mjs`, `scripts/learning.mjs`, `scripts/proef.mjs`, `server.mjs`, `team/jedag.mjs`, `uren.mjs`
- `leverancier`: `kantoor/leveranciers.mjs`, `producten.mjs`
- `leverancier_contact`: `kantoor/leveranciers.mjs`, `producten.mjs`
- `licentie`: `klanten/team.mjs`, `licentie/licentie.mjs`, `scripts/licentie-import.mjs`, `werk/projectauto.mjs`
- `licentie_bericht`: `licentie/licentie.mjs`
- `licentie_herinnering`: `licentie/licentie.mjs`
- `licentie_mail`: `licentie/licentie.mjs`
- `linear_stil`: `kantoor/bronnen.mjs`, `vandaag/open.mjs`
- `locatie_aanwezig`: `kantoorscherm/routes.mjs`, `locatie/herinnering.mjs`, `locatie/routes.mjs`, `scripts/locatie.mjs`
- `locatie_beleid`: `kantoorscherm/routes.mjs`, `locatie/herinnering.mjs`, `locatie/routes.mjs`, `scripts/locatie.mjs`
- `locatie_toestel`: `locatie/routes.mjs`, `scripts/locatie.mjs`
- `login_app`: `klantportaal/login-cli.mjs`, `klantportaal/login.mjs`
- `login_app_toegang`: `klantportaal/login-cli.mjs`, `klantportaal/login.mjs`
- `login_sleutel`: `klantportaal/login.mjs`
- `mail_actie`: `kantoor/motor.mjs`, `kantoor/prijsaanvraag.mjs`, `ketens/mailsync.mjs`, `mail/acties.mjs`, `mail/concepten-ai.mjs`, `mail/notion-todo.mjs`, `mail/planblok.mjs`, `mail/routes.mjs`, `mail/werklijst.mjs`, `offerte-uit-mail.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/mail.mjs`, `scripts/proef.mjs`, `vandaag/open.mjs`
- `mail_actie_beleid`: `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `kantoor/dossier.mjs`, `kantoor/prijsaanvraag.mjs`, `ketens/mailsync.mjs`, `licentie/licentie.mjs`, `mail/acties.mjs`, `mail/koppelregel.mjs`, `mail/notion-todo.mjs`, `mail/planblok.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/werklijst.mjs`, `meldingen/bundel.mjs`, `offerte-uit-mail.mjs`, `orders/inkoopstatus.mjs`, `po/po.mjs`, `reiskosten.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/mail.mjs`
- `mail_afzender_regels`: `mail/acties.mjs`, `mail/bakken.mjs`, `mail/planblok.mjs`, `mail/regels.mjs`, `mail/routes.mjs`, `mail/stil.mjs`, `mail/werklijst.mjs`, `opvolgen/routes.mjs`, `salesapp/routes.mjs`
- `mail_afzender_schaduw`: `mail/regeltabel.mjs`, `mail/weging.mjs`
- `mail_archief_ops`: `mail/routes.mjs`
- `mail_bak`: `kantoor/bronnen.mjs`, `mail/acties.mjs`, `mail/bakken.mjs`, `mail/concepten-ai.mjs`, `mail/notion-todo.mjs`, `mail/planblok.mjs`, `mail/regels.mjs`, `mail/regeltabel.mjs`, `mail/routes.mjs`, `mail/samenvatting.mjs`, `mail/stil.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `push.mjs`, `scripts/proef.mjs`, `vandaag/open.mjs`, `vandaag/overzicht.mjs`
- `mail_bak_correcties`: `mail/bakken.mjs`, `mail/planblok.mjs`, `mail/werklijst.mjs`, `scripts/mail.mjs`
- `mail_board_routes`: `mail/mail-board.mjs`, `mail/routes.mjs`
- `mail_concept_opdracht`: `mail/concept-opdracht.mjs`, `mail/concepten-ai.mjs`, `mail/routes.mjs`, `mail/werklijst.mjs`, `scripts/concept-meting.mjs`, `scripts/proef.mjs`
- `mail_concept_poging`: `mail/concepten-ai.mjs`, `scripts/concept-meting.mjs`
- `mail_concept_schaduw`: `mail/concepten-ai.mjs`
- `mail_concept_verborgen`: `mail/stapel.mjs`
- `mail_concept_verwijderd`: `mail/verwijder.mjs`
- `mail_draft_revisions`: `herstelproef.mjs`, `mail/concepten.mjs`
- `mail_drafts`: `beveiliging/melding.mjs`, `care/ronde.mjs`, `dag/routes.mjs`, `herstelproef.mjs`, `kantoor/bronnen.mjs`, `kantoor/dossier.mjs`, `kantoor/prijsaanvraag.mjs`, `mail/concept-opdracht.mjs`, `mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/naar-gmail.mjs`, `mail/notion-todo.mjs`, `mail/offertewijziging.mjs`, `mail/routes.mjs`, `mail/stapel.mjs`, `mail/werklijst.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `oplevering/oplevering.mjs`, `orders/inkoopstatus.mjs`, `payroll/payroll.mjs`, `po/po.mjs`, `salesapp/routes.mjs`, `scripts/concept-meting.mjs`, `scripts/proef.mjs`, `vandaag/open.mjs`, `verslag/verslag.mjs`, `voortgang/routes.mjs`, `zoek/zoek.mjs`
- `mail_filter`: `mail/filter.mjs`, `mail/routes.mjs`, `mail/samenvatting.mjs`
- `mail_koppelregel`: `klanten/nieuw.mjs`, `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `scripts/mail.mjs`, `werk/projecten.mjs`
- `mail_messages`: `amex/amex.mjs`, `dag/agendapunt.mjs`, `dag/routes.mjs`, `dag/voorbereiding.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `kantoor/bronnen.mjs`, `kantoor/dossier.mjs`, `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`, `ketens/mailsync.mjs`, `ketens/plan.mjs`, `klanten/nieuw.mjs`, `klanten/routes.mjs`, `mail/acties.mjs`, `mail/adrescheck.mjs`, `mail/bakken.mjs`, `mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/domain.mjs`, `mail/filter.mjs`, `mail/gmail/index.mjs`, `mail/koppelregel.mjs`, `mail/mail-board.mjs`, `mail/mailronde.mjs`, `mail/notion-todo.mjs`, `mail/offertewijziging.mjs`, `mail/planblok.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/projectvoorstel.mjs`, `mail/regels.mjs`, `mail/routes.mjs`, `mail/samenvatting.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `notitie-dossier.mjs`, `offerte-uit-mail.mjs`, `orders/inkoopstatus.mjs`, `orders/orders.mjs`, `po/po.mjs`, `producten.mjs`, `push.mjs`, `reiskosten.mjs`, `scherm/routes.mjs`, `scripts/concept-meting.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/mail-tekstherstel.mjs`, `scripts/proef.mjs`, `uren.mjs`, `vandaag/context.mjs`, `vandaag/doorzet.mjs`, `vandaag/overzicht.mjs`, `vandaag/wie.mjs`, `voorbereiding.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`, `zoek/zoek.mjs`
- `mail_planblok_dag`: `mail/planblok.mjs`, `meldingen/bundel.mjs`
- `mail_projectbijlage`: `mail/projectbijlage.mjs`
- `mail_projectlog`: `mail/projectlog-regel.mjs`
- `mail_projectvoorstel`: `mail/projectvoorstel.mjs`
- `mail_read_receipts`: `mail/gmail/index.mjs`, `mail/routes.mjs`, `push.mjs`
- `mail_read_tokens`: `mail/routes.mjs`
- `mail_regel`: `mail/acties.mjs`, `mail/regeltabel.mjs`
- `mail_regel_stand`: `mail/concepten-ai.mjs`, `mail/gmail/index.mjs`, `mail/regels.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `scripts/proef.mjs`
- `mail_regel_treffer`: `mail/regeltabel.mjs`, `mail/weging.mjs`
- `mail_ronde_log`: `mail/mailronde.mjs`
- `mail_samenvatting`: `mail/routes.mjs`, `mail/samenvatting.mjs`
- `mail_signatures`: `gmail.mjs`, `mail/concepten.mjs`
- `mail_sync_labels`: `mail/gmail/index.mjs`, `mail/routes.mjs`, `mail/verzonden.mjs`
- `mail_thread_linear`: `mail/acties.mjs`, `mail/koppelregel.mjs`, `mail/werk.mjs`, `vandaag/overzicht.mjs`, `werk/routes.mjs`
- `mail_thread_projects`: `klanten/nieuw.mjs`, `mail/concepten-ai.mjs`, `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/projectvoorstel.mjs`, `mail/routes.mjs`, `mail/werk.mjs`, `werk/projecten.mjs`
- `mail_threads`: `dag/routes.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `kantoor/bronnen.mjs`, `kantoor/dossier.mjs`, `kantoor/motor.mjs`, `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`, `ketens/mailsync.mjs`, `ketens/plan.mjs`, `ketens/routes.mjs`, `klanten/nieuw.mjs`, `klanten/routes.mjs`, `mail/acties.mjs`, `mail/bakken.mjs`, `mail/concept-opdracht.mjs`, `mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/domain.mjs`, `mail/filter.mjs`, `mail/gmail/index.mjs`, `mail/koppelregel.mjs`, `mail/mail-board.mjs`, `mail/mailronde.mjs`, `mail/naar-gmail.mjs`, `mail/notion-todo.mjs`, `mail/offertewijziging.mjs`, `mail/planblok.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/projectvoorstel.mjs`, `mail/regels.mjs`, `mail/routes.mjs`, `mail/samenvatting.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werk.mjs`, `mail/werklijst.mjs`, `offerte-uit-mail.mjs`, `orders/orders.mjs`, `po/po.mjs`, `push.mjs`, `reiskosten.mjs`, `scherm/routes.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/mail.mjs`, `scripts/proef.mjs`, `vandaag/context.mjs`, `vandaag/doorzet.mjs`, `vandaag/overzicht.mjs`, `vandaag/takenlijst.mjs`, `vandaag/wie.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`, `zoek/zoek.mjs`
- `mail_time_entries`: `mail/werk.mjs`
- `mail_verstuurd`: `dag/routes.mjs`, `mail/verstuur.mjs`
- `mail_wacht`: `mail/wachten.mjs`
- `mail_weging`: `dag/agendapunt.mjs`, `dag/routes.mjs`, `dag/voorbereiding.mjs`, `inkoop/inkoop.mjs`, `kantoor/bronnen.mjs`, `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`, `ketens/mailsync.mjs`, `ketens/routes.mjs`, `klanten/nieuw.mjs`, `klanten/routes.mjs`, `mail/acties.mjs`, `mail/concepten-ai.mjs`, `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `mail/notion-todo.mjs`, `mail/planblok.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/projectvoorstel.mjs`, `mail/regeltabel.mjs`, `mail/routes.mjs`, `mail/samenvatting.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `offerte-uit-mail.mjs`, `push.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/mail.mjs`, `scripts/proef.mjs`, `uren.mjs`, `vandaag/context.mjs`, `vandaag/doorzet.mjs`, `vandaag/overzicht.mjs`, `vandaag/wie.mjs`, `voorbereiding.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`, `zoek/zoek.mjs`
- `mail_weging_dag`: `mail/concepten-ai.mjs`, `mail/offertewijziging.mjs`, `mail/regeltabel.mjs`, `mail/stapel.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `scripts/mail.mjs`
- `mail_werkitem`: `mail/concepten-ai.mjs`, `mail/planblok.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `scripts/proef.mjs`
- `mailbox_grants`: `care/ronde.mjs`, `dag/routes.mjs`, `dag/voorbereiding.mjs`, `gmail.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `kantoor/dossier.mjs`, `klanten/routes.mjs`, `mail/acties.mjs`, `mail/bakken.mjs`, `mail/concept-opdracht.mjs`, `mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/domain.mjs`, `mail/gmail/index.mjs`, `mail/koppelregel.mjs`, `mail/mail-board.mjs`, `mail/naar-gmail.mjs`, `mail/notion-todo.mjs`, `mail/offertewijziging.mjs`, `mail/planblok.mjs`, `mail/projectlog-regel.mjs`, `mail/projectvoorstel.mjs`, `mail/regels.mjs`, `mail/routes.mjs`, `mail/stapel.mjs`, `mail/stil.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werk.mjs`, `mail/werklijst.mjs`, `notitie-dossier.mjs`, `payroll/payroll.mjs`, `po/po.mjs`, `push.mjs`, `reiskosten.mjs`, `salesapp/routes.mjs`, `scherm/routes.mjs`, `scripts/proef.mjs`, `uren.mjs`, `vandaag/overzicht.mjs`, `verslag/verslag.mjs`, `voortgang/routes.mjs`, `werk/routes.mjs`, `zoek/zoek.mjs`
- `mailboxes`: `care/ronde.mjs`, `dag/agendapunt.mjs`, `dag/routes.mjs`, `dag/voorbereiding.mjs`, `gmail.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `kantoor/bronnen.mjs`, `kantoor/dossier.mjs`, `kantoor/motor.mjs`, `kantoor/prijsaanvraag.mjs`, `klanten/nieuw.mjs`, `mail/acties.mjs`, `mail/bakken.mjs`, `mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/domain.mjs`, `mail/filter.mjs`, `mail/gmail/index.mjs`, `mail/koppelregel.mjs`, `mail/mail-board.mjs`, `mail/mailronde.mjs`, `mail/notion-todo.mjs`, `mail/offertewijziging.mjs`, `mail/planblok.mjs`, `mail/projectbijlage.mjs`, `mail/projectlog-regel.mjs`, `mail/regels.mjs`, `mail/routes.mjs`, `mail/samenvatting.mjs`, `mail/stil.mjs`, `mail/wachten.mjs`, `mail/weging.mjs`, `mail/werklijst.mjs`, `notitie-dossier.mjs`, `offerte-uit-mail.mjs`, `payroll/payroll.mjs`, `po/po.mjs`, `push.mjs`, `salesapp/routes.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/mail.mjs`, `scripts/proef.mjs`, `server.mjs`, `uren.mjs`, `vandaag/overzicht.mjs`, `vandaag/wie.mjs`, `verslag/verslag.mjs`, `voorbereiding.mjs`, `voortgang/routes.mjs`, `werk/support.mjs`
- `marketing_beeld`: `marketing/import.mjs`, `marketing/routes.mjs`
- `marketing_lid`: `marketing/routes.mjs`, `scripts/proef.mjs`
- `marketing_pilaar`: `marketing/import.mjs`, `marketing/routes.mjs`, `scripts/proef.mjs`
- `marketing_post`: `marketing/import.mjs`, `marketing/routes.mjs`, `scripts/proef.mjs`
- `mcp_limiet`: `urenmcp/limieten.mjs`
- `meeting_klaar`: `dag/routes.mjs`
- `neryx_box`: `neryx/doc.mjs`, `scripts/neryx-box.mjs`, `werk/projectdoc.mjs`
- `neryx_waarneming`: `neryx/doc.mjs`, `scripts/neryx-box.mjs`, `werk/projectdoc.mjs`
- `notion_archief`: `bedrijf/bedrijf.mjs`, `ketens/ketens-db.mjs`, `klanten/crm-db.mjs`, `notion-archief/archiveer.mjs`, `scripts/strategie.mjs`
- `notion_archief_bestand`: `notion-archief/archiveer.mjs`
- `notitie`: `dag/routes.mjs`, `kantoor/routes.mjs`, `klanten/reis.mjs`, `klanten/team.mjs`, `mail/werklijst.mjs`, `notion-notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `stemnotitie/routes.mjs`, `uren.mjs`, `vandaag/doorzet.mjs`, `verslag/verslag.mjs`, `verslag/webversie.mjs`, `voorbereiding.mjs`, `werk/projecten.mjs`, `werk/projectnotitie.mjs`, `wispr/lezer.mjs`, `zoek/zoek.mjs`
- `notitie_mail`: `notitie-dossier.mjs`, `notities.mjs`, `verslag/verslag.mjs`
- `notitie_todo`: `notitie-ai.mjs`, `notities.mjs`
- `notitie_versie`: `notities.mjs`, `werk/projectnotitie.mjs`
- `notitie_vraag`: `dag/routes.mjs`, `notion-notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `voorbereiding.mjs`
- `offerte`: `beveiliging/bot.mjs`, `care.mjs`, `dag/routes.mjs`, `facturen.mjs`, `financien/routes.mjs`, `kantoor/dossier.mjs`, `kantoor/motor.mjs`, `kantoor/prijsaanvraag.mjs`, `kantoor/routes.mjs`, `kantoor/tips.mjs`, `ketens/mailsync.mjs`, `klanten/reis.mjs`, `klanten/routes.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `licentie/licentie.mjs`, `mail/acties.mjs`, `mail/concepten-ai.mjs`, `mail/koppelregel.mjs`, `mail/offertewijziging.mjs`, `mail/wachten.mjs`, `offerte-uit-mail.mjs`, `ontvangst/ontvangst.mjs`, `oplevering/oplevering.mjs`, `opvolgen/routes.mjs`, `orders/inkoopstatus.mjs`, `orders/inkooptaken.mjs`, `orders/orders.mjs`, `pakbon/pakbon.mjs`, `po/po.mjs`, `regels/routes.mjs`, `sales.mjs`, `salesdb/import.mjs`, `salesdb/kansen.mjs`, `scherm/routes.mjs`, `scripts/droogloop-offertewijziging.mjs`, `scripts/offerte-versie-samenvoegen.mjs`, `termijnen.mjs`, `urenmcp/mcp.mjs`, `voorbereiding.mjs`, `vraagdzt/vraag.mjs`, `webofferte/demo.mjs`, `webofferte/link.mjs`, `webofferte/linkcode.mjs`, `webofferte/proef-upload.mjs`, `webofferte/webofferte.mjs`, `werk/dubbel.mjs`, `werk/projecten.mjs`, `zoek/zoek.mjs`
- `offerte_inkoop`: `kantoor/dossier.mjs`, `kantoor/prijsaanvraag.mjs`, `kantoor/routes.mjs`, `mail/offertewijziging.mjs`, `mail/wachten.mjs`, `orders/inkoopstatus.mjs`, `sales.mjs`
- `offerte_les`: `offerte-uit-mail.mjs`, `sales.mjs`
- `offerte_link`: `webofferte/link.mjs`, `webofferte/linkcode.mjs`
- `offerte_link_bezoek`: `webofferte/link.mjs`
- `offerte_link_code`: `webofferte/linkcode.mjs`
- `offerte_link_mail`: `webofferte/linkcode.mjs`
- `offerte_link_poging`: `webofferte/link.mjs`
- `offerte_link_toestel`: `webofferte/link.mjs`
- `offerte_mail`: `facturen.mjs`, `mail/acties.mjs`, `sales.mjs`
- `offerte_meekijker`: `webofferte/webofferte.mjs`
- `offerte_tekening`: `sales.mjs`
- `offerte_versie`: `acquisitie/routes.mjs`, `financien/routes.mjs`, `herstelproef.mjs`, `kantoor/bronnen.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `orders/orders.mjs`, `sales.mjs`, `salesapp/routes.mjs`, `scripts/offerte-versie-samenvoegen.mjs`, `webofferte/demo.mjs`, `webofferte/link.mjs`, `webofferte/webofferte.mjs`
- `offerte_web`: `klantportaal/routes.mjs`, `webofferte/demo.mjs`, `webofferte/link.mjs`, `webofferte/webofferte.mjs`
- `offerte_web_besluit`: `webofferte/webofferte.mjs`
- `offerte_web_bestand`: `webofferte/demo.mjs`, `webofferte/webofferte.mjs`
- `offerte_web_opmerking`: `webofferte/webofferte.mjs`
- `offerte_web_upload`: `webofferte/webofferte.mjs`
- `ontvangst`: `ontvangst/ontvangst.mjs`
- `open_kern`: `server.mjs`
- `open_rust`: `kantoor/bronnen.mjs`, `kantoor/routes.mjs`, `vandaag/open.mjs`
- `operations`: `mail/domain.mjs`
- `oplevering`: `klanten/reis.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs`, `scripts/oplevering.mjs`, `werk/projecten.mjs`
- `oplevering_akkoord`: `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs`
- `oplevering_akkoordcode`: `oplevering/akkoord.mjs`
- `oplevering_mail`: `oplevering/akkoord.mjs`
- `oplevering_punt`: `klanten/reis.mjs`, `klantportaal/proef.mjs`, `oplevering/oplevering.mjs`
- `oplevering_uitnodiging`: `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs`
- `opmerking_foto`: `werk/foto.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`
- `order_inkoop_actie`: `licentie/licentie.mjs`, `orders/inkoopstatus.mjs`, `orders/orders.mjs`
- `outbox`: `mail/domain.mjs`
- `pakbon`: `pakbon/pakbon.mjs`, `regels/routes.mjs`
- `payroll_maand`: `payroll/payroll.mjs`
- `payroll_overzicht`: `payroll/payroll.mjs`
- `personal_fit`: `fit/opslag.mjs`, `scripts/fit.mjs`
- `personal_groei`: `groei/leren.mjs`, `groei/rapport.mjs`, `groei/routes.mjs`, `kantoor/tips.mjs`, `scripts/groei.mjs`, `scripts/proef.mjs`
- `personal_verbouwing`: `verbouwing/routes.mjs`
- `plek`: `urenapp/routes.mjs`, `vertrekadres.mjs`
- `po_order`: `facturen.mjs`, `mail/koppelregel.mjs`, `orders/inkoopstatus.mjs`, `orders/orders.mjs`, `po/po.mjs`
- `prijsregel`: `producten.mjs`
- `prijsregel_historie`: `producten.mjs`
- `product`: `offerte-uit-mail.mjs`, `orders/inkooptaken.mjs`, `privacyfilter.mjs`, `producten-notion.mjs`, `producten.mjs`, `sales.mjs`, `vraagdzt/vraag.mjs`, `werk/projectdoc.mjs`
- `product_media`: `producten-notion.mjs`, `producten.mjs`, `werk/projectdoc.mjs`
- `product_prijs`: `huisstijl/routes.mjs`, `offerte-uit-mail.mjs`, `orders/inkooptaken.mjs`, `producten-notion.mjs`, `producten.mjs`
- `product_rol`: `producten.mjs`
- `profiel`: `profiel/routes.mjs`, `seizoen/routes.mjs`
- `project`: `amex/amex.mjs`, `beveiliging/bot.mjs`, `care.mjs`, `dag/routes.mjs`, `declaraties.mjs`, `docmap/docmap.mjs`, `documenten/routes.mjs`, `eigentodo/routes.mjs`, `facturen.mjs`, `harvest.mjs`, `huisstijl/routes.mjs`, `inkoop/exact.mjs`, `inkoop/inkoop.mjs`, `inkooporder/inkooporder.mjs`, `kantoor/feedback.mjs`, `kantoor/vraag.mjs`, `kantoorscherm/routes.mjs`, `klanten/documenten.mjs`, `klanten/nieuw.mjs`, `klanten/reis.mjs`, `klanten/routes.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/login.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `licentie/licentie.mjs`, `mail/acties.mjs`, `mail/concepten-ai.mjs`, `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `mail/projectbijlage.mjs`, `mail/projectvoorstel.mjs`, `mail/routes.mjs`, `mail/werk.mjs`, `neryx/doc.mjs`, `notion-notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `ontvangst/ontvangst.mjs`, `oplevering/akkoord.mjs`, `oplevering/oplevering.mjs`, `orders/inkoopstatus.mjs`, `orders/inkooptaken.mjs`, `orders/orders.mjs`, `overstap.mjs`, `pakbon/pakbon.mjs`, `payroll/payroll.mjs`, `regels/routes.mjs`, `reiskosten.mjs`, `ritnalopen.mjs`, `ritten.mjs`, `sales.mjs`, `salesdb/kansen.mjs`, `scope/scope.mjs`, `scripts/neryx-box.mjs`, `scripts/oplevering.mjs`, `scripts/proef.mjs`, `scripts/werk.mjs`, `server.mjs`, `stemnotitie/routes.mjs`, `strategie/routes.mjs`, `teambord/routes.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `urenimport.mjs`, `urenmcp/mcp.mjs`, `vandaag/wie.mjs`, `verslag/verslag.mjs`, `verslag/webversie.mjs`, `voorbereiding.mjs`, `voortgang/routes.mjs`, `vraagdzt/vraag.mjs`, `webofferte/webofferte.mjs`, `werk/dubbel.mjs`, `werk/lezers.mjs`, `werk/overleg.mjs`, `werk/projectauto.mjs`, `werk/projectdoc-import.mjs`, `werk/projectdoc.mjs`, `werk/projecten.mjs`, `werk/projectlog.mjs`, `werk/projectnotitie.mjs`, `werk/projecttaken.mjs`, `werk/routes.mjs`, `werk/signalen.mjs`, `werk/spiegel.mjs`, `werk/storing.mjs`, `zoek/zoek.mjs`
- `project_auto`: `werk/projectauto.mjs`
- `project_docmap`: `docmap/docmap.mjs`
- `project_log`: `mail/koppelregel.mjs`, `mail/projectlog-regel.mjs`, `mail/projectvoorstel.mjs`, `oplevering/oplevering.mjs`, `werk/projecten.mjs`, `werk/projectlog.mjs`
- `project_partner`: `orders/inkooptaken.mjs`, `werk/partner.mjs`, `werk/projecten.mjs`
- `project_taak`: `harvest.mjs`, `klanten/nieuw.mjs`, `sales.mjs`, `scripts/proef.mjs`, `server.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `urenimport.mjs`, `werk/dubbel.mjs`, `werk/projecten.mjs`
- `projectdoc`: `beveiliging/bot.mjs`, `beveiliging/melding.mjs`, `herstelproef.mjs`, `kantoorscherm/routes.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `licentie/licentie.mjs`, `neryx/doc.mjs`, `scripts/proef.mjs`, `urenmcp/mcp.mjs`, `werk/engineering.mjs`, `werk/projectdoc-import.mjs`, `werk/projectdoc.mjs`, `werk/projecten.mjs`, `werk/projectnotitie.mjs`, `werk/routes.mjs`, `werk/storing.mjs`, `werk/troubleshoot.mjs`
- `projectdoc_engineering`: `werk/projectdoc.mjs`
- `projectdoc_foto`: `werk/projectdoc.mjs`
- `projectdoc_kabel`: `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `vraagdzt/vraag.mjs`, `werk/engineering.mjs`, `werk/projectdoc.mjs`
- `projectdoc_modelfoto`: `werk/projectdoc.mjs`
- `projectdoc_pin`: `klantportaal/demo.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `werk/projectdoc.mjs`
- `projectdoc_punt`: `neryx/doc.mjs`, `scripts/proef.mjs`, `urenmcp/mcp.mjs`, `voortgang/routes.mjs`, `werk/projectdoc.mjs`
- `projectdoc_software`: `beveiliging/bot.mjs`, `licentie/licentie.mjs`
- `projectdoc_tekening`: `klantportaal/demo.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `werk/projectdoc.mjs`
- `projectdoc_versie`: `neryx/doc.mjs`, `werk/projectdoc.mjs`
- `projectdoc_vervanging`: `klantportaal/routes.mjs`, `werk/projectdoc.mjs`
- `projectfase`: `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `oplevering/oplevering.mjs`, `orders/inkooptaken.mjs`, `orders/orders.mjs`, `sales.mjs`, `scripts/proef.mjs`, `urenmcp/mcp.mjs`, `werk/dubbel.mjs`, `werk/projectauto.mjs`, `werk/projecten.mjs`, `werk/projectnotitie.mjs`, `werk/projecttaken.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`
- `projectnotitie`: `notitie-ai.mjs`, `notitie-dossier.mjs`, `server.mjs`, `werk/projectnotitie.mjs`
- `projectstap`: `documenten/routes.mjs`, `eigentodo/routes.mjs`, `hr/cijfers.mjs`, `inbox/routes.mjs`, `inkooporder/inkooporder.mjs`, `klanten/inkoop.mjs`, `klanten/reis.mjs`, `klanten/team.mjs`, `klantportaal/proef.mjs`, `klantportaal/routes.mjs`, `licentie/licentie.mjs`, `mail/mailronde.mjs`, `notitie-dossier.mjs`, `notities.mjs`, `ontvangst/ontvangst.mjs`, `oplevering/oplevering.mjs`, `orders/inkoopstatus.mjs`, `orders/inkooptaken.mjs`, `orders/orders.mjs`, `scripts/proef.mjs`, `scripts/werk.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `urenmcp/mcp.mjs`, `vandaag/takenlijst.mjs`, `verslag/verslag.mjs`, `werk/dubbel.mjs`, `werk/lezers.mjs`, `werk/overleg.mjs`, `werk/projectauto.mjs`, `werk/projecten.mjs`, `werk/projectlog.mjs`, `werk/projectnotitie.mjs`, `werk/projecttaken.mjs`, `werk/routes.mjs`, `werk/signalen.mjs`, `zoek/zoek.mjs`
- `projectstap_opmerking`: `inbox/routes.mjs`, `klanten/inkoop.mjs`, `klantportaal/routes.mjs`, `werk/overleg.mjs`, `werk/projecten.mjs`, `werk/signalen.mjs`
- `projectstap_relatie`: `orders/orders.mjs`, `werk/projecten.mjs`
- `projectstap_uur`: `server.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `werk/projecten.mjs`
- `projectstap_weg`: `scripts/werk.mjs`, `werk/projecttaken.mjs`
- `projecttaak_notion`: `scripts/werk.mjs`, `server.mjs`, `werk/projecttaken.mjs`
- `projectvoorstel`: `werk/projecten.mjs`
- `push_bericht`: `mail/stil.mjs`, `push.mjs`, `scripts/mail.mjs`
- `push_dag`: `fit/coach.mjs`, `meldingen/bundel.mjs`, `scripts/meldingen.mjs`
- `push_toestel`: `fit/coach.mjs`, `groei/rapport.mjs`, `kantoor/motor.mjs`, `learning/push.mjs`, `learning/routes.mjs`, `locatie/herinnering.mjs`, `mail/routes.mjs`, `mail/stil.mjs`, `meldingen/bundel.mjs`, `notitie-dossier.mjs`, `ontvangst/ontvangst.mjs`, `push.mjs`, `regels/routes.mjs`, `scripts/learning.mjs`, `scripts/mail.mjs`, `scripts/meldingen.mjs`, `scripts/proef.mjs`, `scripts/uren.mjs`, `seizoen/push.mjs`, `teambord/routes.mjs`, `urenapp/herinnering.mjs`, `urenapp/routes.mjs`, `werk/escalatie.mjs`, `werk/projecten.mjs`, `werk/push.mjs`
- `push_urgent`: `meldingen/bundel.mjs`, `scripts/meldingen.mjs`
- `push_vertrek`: `meldingen/bundel.mjs`, `scripts/meldingen.mjs`
- `regel_treffer`: `regels/routes.mjs`
- `reis`: `amex/amex.mjs`, `declaraties.mjs`, `reiskosten.mjs`
- `reis_boeking`: `amex/amex.mjs`, `reiskosten.mjs`
- `reis_gepland`: `reiskosten.mjs`
- `reis_plek`: `declaraties.mjs`, `reiskosten.mjs`
- `release`: `kantoor/feedback.mjs`, `releases/release.mjs`, `releases/releases.mjs`
- `release_gezien`: `releases/releases.mjs`
- `rinkel_gesprek`: `rinkel/routes.mjs`, `scripts/rinkel.mjs`
- `rinkel_sleutel`: `rinkel/routes.mjs`, `scripts/rinkel.mjs`
- `rit`: `amex/amex.mjs`, `dag/voorbereiding.mjs`, `declaraties.mjs`, `facturen.mjs`, `payroll/payroll.mjs`, `reiskosten.mjs`, `ritnalopen.mjs`, `ritten.mjs`, `server.mjs`, `urenapp/routes.mjs`, `urenmcp/mcp.mjs`
- `rit_doorbelasting`: `overstap.mjs`, `ritten.mjs`
- `rit_export`: `ritten.mjs`
- `rit_tarief`: `ritten.mjs`, `scripts/proef.mjs`
- `rol_permissie`: `beveiliging/melding.mjs`, `klantportaal/routes.mjs`, `sales.mjs`, `scripts/harvest-betaald.mjs`, `scripts/salesapp.mjs`, `server.mjs`, `uren.mjs`, `verslag/verslag.mjs`, `werk/escalatie.mjs`, `werk/kern.mjs`, `werk/routes.mjs`
- `scherm_sessie`: `chat/routes.mjs`
- `scope_import`: `scope/scope.mjs`
- `scope_levering`: `scope/scope.mjs`
- `scope_product`: `scope/scope.mjs`
- `scope_wijziging`: `scope/scope.mjs`
- `seizoen`: `seizoen/routes.mjs`
- `seizoen_push`: `seizoen/push.mjs`
- `sessie`: `achtergrond.mjs`, `google-login.mjs`, `klantportaal/login.mjs`, `klantportaal/routes.mjs`, `server.mjs`
- `stem_notitie`: `notities.mjs`, `scripts/stemnotitie.mjs`, `stemnotitie/routes.mjs`
- `stem_toestel`: `scripts/proef.mjs`, `scripts/stemnotitie.mjs`, `stemnotitie/routes.mjs`
- `stijl_document`: `huisstijl/routes.mjs`, `huisstijl/stijl-cli.mjs`
- `strategie_adviseur`: `scripts/strategie.mjs`, `strategie/routes.mjs`
- `strategie_document`: `scripts/strategie.mjs`, `strategie/routes.mjs`
- `strategie_vraag`: `scripts/strategie.mjs`, `strategie/routes.mjs`
- `support_bericht`: `mail/gmail/index.mjs`, `werk/support.mjs`
- `support_dienst`: `werk/escalatie.mjs`
- `support_escalatie`: `werk/escalatie-schakelaar.mjs`, `werk/escalatie.mjs`
- `taak`: `care.mjs`, `care/rapport.mjs`, `facturen.mjs`, `harvest.mjs`, `klanten/nieuw.mjs`, `mail/werk.mjs`, `payroll/payroll.mjs`, `reiskosten.mjs`, `ritnalopen.mjs`, `sales.mjs`, `scripts/proef.mjs`, `server.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `urenimport.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`
- `tarief`: `harvest.mjs`, `overstap.mjs`, `scripts/proef.mjs`, `uren.mjs`
- `teambord_modus`: `scripts/proef.mjs`, `teambord/routes.mjs`, `werk/escalatie.mjs`
- `thread_work_links`: `mail/acties.mjs`, `mail/domain.mjs`, `mail/mail-board.mjs`, `mail/routes.mjs`
- `timer`: `scripts/proef.mjs`, `teambord/routes.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `werk/routes.mjs`
- `todo`: `locatie/herinnering.mjs`, `mail/mailronde.mjs`, `mail/todo-db.mjs`, `teambord/routes.mjs`
- `toegang_verbinding`: `werk/projectdoc.mjs`
- `triage_actie`: `scripts/triage.mjs`, `triage/ronde.mjs`, `triage/routes.mjs`
- `uren_herinnering_dag`: `scripts/uren.mjs`, `urenapp/herinnering.mjs`
- `uur`: `amex/amex.mjs`, `care.mjs`, `care/rapport.mjs`, `facturen.mjs`, `harvest.mjs`, `hr/cijfers.mjs`, `kantoor/bronnen.mjs`, `klanten/routes.mjs`, `mail/werk.mjs`, `overstap.mjs`, `payroll/payroll.mjs`, `reiskosten.mjs`, `ritnalopen.mjs`, `ritten.mjs`, `scripts/proef.mjs`, `scripts/uren.mjs`, `server.mjs`, `team/jedag.mjs`, `uren.mjs`, `urenapp/herinnering.mjs`, `urenapp/routes.mjs`, `urenimport.mjs`, `urenmcp/mcp.mjs`, `vandaag/wie.mjs`, `verlof/routes.mjs`, `werk/projecten.mjs`, `werk/routes.mjs`, `wieiswaar/routes.mjs`
- `uur_assistent`: `uren.mjs`, `urenapp/routes.mjs`
- `uur_week`: `bank.mjs`, `declaraties.mjs`, `declaraties/bundel.mjs`, `harvest.mjs`, `hr/cijfers.mjs`, `hulp.mjs`, `payroll/payroll.mjs`, `reiskosten.mjs`, `ritten.mjs`, `scripts/proef.mjs`, `server.mjs`, `team/jedag.mjs`, `uren.mjs`
- `verlof`: `scripts/proef.mjs`, `urenapp/herinnering.mjs`, `verlof/routes.mjs`
- `voortgang_bron`: `voortgang/routes.mjs`
- `voortgang_rij`: `voortgang/routes.mjs`
- `vraag`: `kantoor/vraag.mjs`, `scripts/vraag.mjs`
- `vraagdzt_vraag`: `vraagdzt/vraag.mjs`
- `web_aanvraag`: `scripts/webaanvraag.mjs`, `webaanvraag/aanvraag.mjs`
- `web_aanvraag_afgekeurd`: `achtergrond.mjs`, `webaanvraag/aanvraag.mjs`
- `werk_alias`: `kantoor/linear.mjs`, `uren.mjs`, `vraagdzt/vraag.mjs`, `werk/lezers.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`, `werk/support.mjs`
- `werk_antwoord`: `werk/support.mjs`
- `werk_linear_project`: `klanten/inkoop.mjs`, `scripts/werk.mjs`, `werk/lezers.mjs`, `werk/spiegel.mjs`
- `werk_mail`: `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `werk/support.mjs`
- `werk_mail_in`: `werk/support.mjs`
- `werk_overdracht`: `scripts/proef.mjs`, `werk/overleg.mjs`, `werk/routes.mjs`
- `werk_overdracht_keuze`: `werk/overleg.mjs`
- `werk_overdracht_regel`: `werk/overleg.mjs`
- `werk_push`: `werk/push.mjs`
- `werk_ruis`: `werk/spiegel.mjs`, `werk/support.mjs`
- `werk_spiegel`: `scripts/werk.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`
- `werk_terugkerend`: `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `werk/overleg.mjs`, `werk/routes.mjs`, `werk/terugkerend.mjs`
- `werk_troubleshoot`: `vraagdzt/vraag.mjs`, `werk/troubleshoot.mjs`
- `werk_uitleg`: `werk/routes.mjs`
- `werk_updatevraag`: `werk/overleg.mjs`, `werk/routes.mjs`
- `werk_uur`: `klanten/nieuw.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `werk/routes.mjs`
- `werkbericht`: `inbox/routes.mjs`, `klanten/inkoop.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `scripts/werk.mjs`, `webofferte/webofferte.mjs`, `werk/kern.mjs`, `werk/lezers.mjs`, `werk/overleg.mjs`, `werk/routes.mjs`, `werk/signalen.mjs`, `werk/spiegel.mjs`, `werk/stagepool.mjs`, `werk/storing.mjs`, `werk/support.mjs`
- `werkbijlage`: `scripts/werk.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`
- `werkbijlage_item`: `scripts/werk.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`
- `werkitem`: `beveiliging/bot.mjs`, `beveiliging/melding.mjs`, `care/rapport.mjs`, `deel/routes.mjs`, `documenten/routes.mjs`, `hr/cijfers.mjs`, `inbox/routes.mjs`, `kantoor/feedback.mjs`, `kantoor/linear.mjs`, `kantoorscherm/routes.mjs`, `klanten/inkoop.mjs`, `klanten/nieuw.mjs`, `klanten/reis.mjs`, `klanten/team.mjs`, `klantportaal/demo.mjs`, `klantportaal/routes.mjs`, `mail/koppelregel.mjs`, `mail/mailronde.mjs`, `mail/werk.mjs`, `orders/inkoopstatus.mjs`, `orders/inkooptaken.mjs`, `orders/orders.mjs`, `scripts/proef.mjs`, `scripts/werk.mjs`, `sectie/sectie.mjs`, `seizoen/routes.mjs`, `uren.mjs`, `urenapp/routes.mjs`, `urenmcp/mcp.mjs`, `vandaag/takenlijst.mjs`, `vraagdzt/vraag.mjs`, `werk/escalatie.mjs`, `werk/lezers.mjs`, `werk/overleg.mjs`, `werk/projectdoc.mjs`, `werk/projecten.mjs`, `werk/projectlog.mjs`, `werk/projecttaken.mjs`, `werk/push.mjs`, `werk/routes.mjs`, `werk/signalen.mjs`, `werk/spiegel.mjs`, `werk/stagepool.mjs`, `werk/storing.mjs`, `werk/support.mjs`, `werk/terugkerend.mjs`, `zoek/zoek.mjs`
- `werklabel`: `werk/routes.mjs`
- `werknemer_werkplek`: `scripts/werknemers.mjs`, `werknemers/routes.mjs`
- `werkrelatie`: `werk/routes.mjs`, `werk/spiegel.mjs`
- `wieiswaar_bron`: `wieiswaar/beheer.mjs`, `wieiswaar/routes.mjs`
- `wieiswaar_stand`: `wieiswaar/beheer.mjs`, `wieiswaar/routes.mjs`
- `wispr_meeting`: `verslag/verslag.mjs`, `verslag/webversie.mjs`, `werk/projectnotitie.mjs`, `wispr/lezer.mjs`
- `work_items`: `mail/domain.mjs`, `mail/mail-board.mjs`, `mail/routes.mjs`
- `zending`: `klantportaal/demo.mjs`, `klantportaal/routes.mjs`
