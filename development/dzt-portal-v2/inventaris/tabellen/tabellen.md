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

Welke bestanden een tabel gebruiken: [gebruik-per-tabel.md](gebruik-per-tabel.md).
