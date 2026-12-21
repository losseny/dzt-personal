# Datamodel: gegevens

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Dit bestand is de wijzer op alle tabellen: per groep het aantal en de namen. Wat er in een tabel staat, in welke migratie en op welke regel hij is gemaakt, de kolommen bij het maken en de rechten van de app-rol staan in het bestand van de groep. Welke code een tabel leest of schrijft staat in [inventaris/tabellen/gebruik-per-tabel.md](../../../inventaris/tabellen/gebruik-per-tabel.md) en bij de module die de tabel gebruikt.

## Tabellen per groep

Samen 385 tabellen: 384 uit een `CREATE TABLE` in `migraties/*.sql` en `schema_migratie` uit `db.mjs:95` (telling op het meetpunt). De kolom Migraties telt de bestanden waarin de tabellen van de groep zijn gemaakt.

| Groep | Tabellen | Namen | Migraties |
|---|---|---|---|
| [DAT-08](functionaliteiten/platform/dat-08-stamdata.md) Stamdata: gebruikers, klanten, projecten en taken | 5 | `gebruiker`, `klant`, `taak`, `project`, `project_taak` | 1 |
| [DAT-09](functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) Identiteit, rollen en rechten | 9 | `rol_permissie`, `gebruiker_uit`, `sessie`, `inlog_fout`, `eigenaar_slot`, `eigenaar_passkey`, `eigenaar_herstelcode`, `eigenaar_ontgrendeling`, `mcp_limiet` | 6 |
| [DAT-10](functionaliteiten/platform/dat-10-audit-en-idempotentie.md) Audit, idempotentie en het logboek van migraties | 3 | `audit_event`, `command_receipt`, `schema_migratie` | 2 |
| [DAT-11](functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md) Vlaggen, instellingen en bedrijfsgegevens | 3 | `feature_flag`, `instelling`, `bedrijf_gegeven` | 3 |
| [DAT-12](functionaliteiten/platform/dat-12-externe-koppelingen-en-archief.md) Externe koppelingen en het Notion-archief | 4 | `externe_ref`, `externe_bron`, `notion_archief`, `notion_archief_bestand` | 2 |
| [DAT-13](functionaliteiten/platform/dat-13-push-en-meldingen.md) Push en meldingen | 5 | `push_toestel`, `push_bericht`, `push_dag`, `push_urgent`, `push_vertrek` | 4 |
| [DAT-14](functionaliteiten/platform/dat-14-beveiliging.md) Beveiliging: de securitybot | 6 | `advisory`, `advisory_treffer`, `beveiliging_cursor`, `beveiliging_dagmail`, `beveiliging_teammail`, `projectdoc_software` | 3 |
| [DAT-15](functionaliteiten/uren-en-geld/dat-15-uren.md) Uren | 11 | `uur`, `uur_week`, `timer`, `tarief`, `agenda_auto_run`, `uur_assistent`, `uren_herinnering_dag`, `plek`, `app_feedback`, `projectstap_uur`, `werk_uur` | 9 |
| [DAT-16](functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) Ritten, reizen en declaraties | 11 | `rit`, `rit_tarief`, `rit_export`, `rit_doorbelasting`, `gebruiker_vertrekadres`, `declaratie`, `declaratie_bundel`, `reis`, `reis_boeking`, `reis_plek`, `reis_gepland` | 8 |
| [DAT-17](functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) Verlof, payroll en HR | 5 | `verlof`, `payroll_maand`, `payroll_overzicht`, `hr_medewerker`, `hr_item` | 4 |
| [DAT-18](functionaliteiten/uren-en-geld/dat-18-facturen.md) Facturen en de overdracht naar de boekhouding | 9 | `factuur`, `factuur_regel`, `factuur_teller`, `factuur_mail`, `factuur_exact`, `harvest_factuur`, `harvest_exact`, `exact_bestemming`, `exact_verzending` | 6 |
| [DAT-19](functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) Bank, Amex en geldcategorieën | 9 | `bank_import`, `bank_afschrift`, `bank_transactie`, `geld_categorie`, `geld_regel`, `amex_import`, `amex_transactie`, `amex_vergoeding`, `amex_fleur_mail` | 5 |
| [DAT-20](functionaliteiten/uren-en-geld/dat-20-schema-finance.md) Het schema finance (financieel dashboard) | 6 | `finance.instelling`, `finance.begroting`, `finance.poort`, `finance.terugkerend`, `finance.historie_import`, `finance.historie` | 1 |
| [DAT-21](functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) Inkoop, orders en leveranciers | 11 | `inkoopfactuur`, `inkoop_leverancier`, `inkoop_exact`, `po_order`, `inkooporder`, `order_inkoop_actie`, `leverancier`, `leverancier_contact`, `ontvangst`, `pakbon`, `zending` | 10 |
| [DAT-22](functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) Sales: kansen, opvolgen, leads en aanvragen | 12 | `deal`, `deal_opvolging`, `deal_actie`, `deal_contact`, `deal_historie`, `deal_notitie`, `kantoor_lead`, `acquisitie_bewijs`, `acquisitie_feit`, `acquisitie_lead`, `web_aanvraag`, `web_aanvraag_afgekeurd` | 7 |
| [DAT-23](functionaliteiten/sales/dat-23-offertes.md) Offertes en offerteversies | 6 | `offerte`, `offerte_versie`, `offerte_mail`, `offerte_inkoop`, `offerte_tekening`, `offerte_les` | 6 |
| [DAT-24](functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) De offerte als webpagina en de persoonlijke link | 12 | `offerte_web`, `offerte_web_besluit`, `offerte_web_bestand`, `offerte_web_opmerking`, `offerte_web_upload`, `offerte_meekijker`, `offerte_link`, `offerte_link_bezoek`, `offerte_link_poging`, `offerte_link_toestel`, `offerte_link_code`, `offerte_link_mail` | 5 |
| [DAT-25](functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) Producten, prijzen en scope | 10 | `product`, `product_prijs`, `product_media`, `prijsregel`, `prijsregel_historie`, `product_rol`, `scope_product`, `scope_wijziging`, `scope_levering`, `scope_import` | 4 |
| [DAT-26](functionaliteiten/sales/dat-26-marketing-en-content.md) Marketing en content | 5 | `marketing_lid`, `marketing_pilaar`, `marketing_post`, `marketing_beeld`, `content_item` | 2 |
| [DAT-27](functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) Klanten: documenten, contacten en dossier | 7 | `klant_document`, `klant_document_versie`, `klant_contact`, `klant_signaal`, `dossier_item`, `dossier_notion`, `crm_pagina` | 6 |
| [DAT-28](functionaliteiten/klanten/dat-28-care-en-storingen.md) Care-contracten, klantreis en storingen | 6 | `care_contract`, `care_moment`, `care_rapport`, `care_mail`, `apparaat`, `apparaat_melding` | 5 |
| [DAT-29](functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) Klantportaal en de login van klanten | 10 | `klant_toegang`, `klant_login`, `klant_herstelcode`, `klant_passkey`, `klant_mailcode`, `klant_toestel`, `klant_mail`, `login_app`, `login_app_toegang`, `login_sleutel` | 5 |
| [DAT-30](functionaliteiten/werk/dat-30-tickets-en-support.md) Tickets en support | 27 | `werkitem`, `werkbericht`, `werk_alias`, `werk_spiegel`, `werkrelatie`, `werk_linear_project`, `werkbijlage`, `werkbijlage_item`, `werklabel`, `werk_push`, `werk_terugkerend`, `support_bericht`, `werk_mail`, `werk_mail_in`, `werk_ruis`, `werk_antwoord`, `werk_overdracht`, `werk_overdracht_keuze`, `werk_overdracht_regel`, `werk_updatevraag`, `werk_uitleg`, `werk_troubleshoot`, `support_dienst`, `support_escalatie`, `toegang_verbinding`, `triage_actie`, `opmerking_foto` | 15 |
| [DAT-31](functionaliteiten/werk/dat-31-projecten.md) Projecten: fases, taken en log | 13 | `projectfase`, `projectstap`, `projectstap_weg`, `projectstap_opmerking`, `projectstap_relatie`, `projectvoorstel`, `projecttaak_notion`, `project_partner`, `projectnotitie`, `project_log`, `project_auto`, `project_docmap`, `teambord_modus` | 12 |
| [DAT-32](functionaliteiten/werk/dat-32-projectdocumentatie.md) Projectdocumentatie | 12 | `projectdoc`, `projectdoc_foto`, `projectdoc_modelfoto`, `projectdoc_tekening`, `projectdoc_pin`, `projectdoc_kabel`, `projectdoc_vervanging`, `projectdoc_engineering`, `projectdoc_punt`, `projectdoc_versie`, `neryx_box`, `neryx_waarneming` | 9 |
| [DAT-33](functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) Oplevering, licenties en documenten | 13 | `oplevering`, `oplevering_punt`, `oplevering_uitnodiging`, `oplevering_akkoordcode`, `oplevering_mail`, `oplevering_akkoord`, `licentie`, `licentie_bericht`, `licentie_herinnering`, `licentie_mail`, `documenten`, `document_kopie`, `stijl_document` | 7 |
| [DAT-34](functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) Mail: mailboxen, gesprekken en de koppeling met Gmail | 21 | `app_users`, `mailboxes`, `mailbox_grants`, `mail_threads`, `mail_messages`, `work_items`, `thread_work_links`, `operations`, `outbox`, `audit_events`, `integration_operations`, `mail_board_routes`, `gmail_connections`, `gmail_oauth_states`, `gmail_quarantine`, `gmail_sync_state`, `mail_read_receipts`, `mail_read_tokens`, `mail_sync_labels`, `mail_archief_ops`, `mail_ronde_log` | 7 |
| [DAT-35](functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) Mail: concepten, handtekeningen en versturen | 9 | `mail_drafts`, `mail_draft_revisions`, `mail_signatures`, `mail_concept_poging`, `mail_concept_opdracht`, `mail_concept_schaduw`, `mail_concept_verborgen`, `mail_concept_verwijderd`, `mail_verstuurd` | 6 |
| [DAT-36](functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) Mail: bakken, weging, regels en acties | 15 | `mail_bak`, `mail_bak_correcties`, `mail_afzender_regels`, `mail_afzender_schaduw`, `mail_regel_stand`, `mail_regel`, `mail_regel_treffer`, `mail_weging`, `mail_weging_dag`, `mail_wacht`, `mail_actie`, `mail_actie_beleid`, `mail_filter`, `mail_samenvatting`, `mail_planblok_dag` | 10 |
| [DAT-37](functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) Mail aan werk: projecten, tickets, ketens en todo's | 10 | `mail_thread_projects`, `mail_thread_linear`, `mail_time_entries`, `mail_werkitem`, `mail_koppelregel`, `mail_projectlog`, `mail_projectvoorstel`, `mail_projectbijlage`, `keten_mail`, `todo` | 7 |
| [DAT-38](functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) Inbox, chat, eigen todo, delen en bellen | 11 | `inbox`, `chat_gesprek`, `chat_lid`, `chat_bericht`, `chat_reactie`, `scherm_sessie`, `eigen_todo`, `deel_toestel`, `deelbericht`, `rinkel_sleutel`, `rinkel_gesprek` | 7 |
| [DAT-39](functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) Kantoor en assistent | 20 | `kantoor_bericht`, `kantoor_open`, `kantoor_schrijft`, `kantoor_teller`, `kantoor_afgewezen`, `kantoor_gemeld`, `kantoor_les`, `kantoor_recht`, `linear_stil`, `open_rust`, `open_kern`, `board_tip`, `vraag`, `vraagdzt_vraag`, `denktank`, `gespreknotitie`, `regel_treffer`, `meeting_klaar`, `idee_toestel`, `idee_opname` | 14 |
| [DAT-40](functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) Team: profiel, feedback, releases en AI-werknemers | 11 | `profiel`, `dashboard_keuze`, `feedback`, `release`, `release_gezien`, `werknemer_werkplek`, `ai_sessie`, `ai_gebeurtenis`, `voortgang_rij`, `voortgang_bron`, `codex_publicatie` | 7 |
| [DAT-41](functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) Notities, kennisbank en verslagen | 13 | `notitie`, `notitie_versie`, `notitie_vraag`, `notitie_todo`, `notitie_mail`, `stem_toestel`, `stem_notitie`, `wispr_meeting`, `kennis_item`, `kennis_vraag`, `kennis_beeld`, `kennis_versie`, `kennis_bijlage` | 10 |
| [DAT-42](functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) Locatie en aanwezigheid | 6 | `locatie_beleid`, `locatie_toestel`, `locatie_aanwezig`, `aanwezig_zelf`, `wieiswaar_stand`, `wieiswaar_bron` | 3 |
| [DAT-43](functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) Het schema learning en het seizoen | 18 | `learning.profiel`, `learning.stuk`, `learning.antwoord`, `learning.herhaal`, `learning.inlevering`, `learning.vraag`, `learning.week0`, `learning.onboarding`, `learning.extra`, `learning.dagtaak`, `learning.push_dag`, `learning.stukvragen`, `learning.nieuws`, `learning.nieuws_gelezen`, `learning.doel`, `learning.stage`, `seizoen`, `seizoen_push` | 9 |
| [DAT-44](functionaliteiten/prive/dat-44-prive-schemas.md) De privé-schema's van de eigenaar | 18 | `personal_fit.programs`, `personal_fit.sessions`, `personal_fit.calendar_links`, `personal_fit.checkins`, `personal_fit.commands`, `personal_fit.sync_state`, `personal_verbouwing.woning`, `personal_verbouwing.stap`, `personal_verbouwing.taak`, `personal_groei.roadmap`, `personal_groei.fase`, `personal_groei.stap`, `personal_groei.afvink`, `personal_groei.leer_boek`, `personal_groei.leer_stuk`, `personal_groei.leer_herhaal`, `personal_groei.leer_vraag`, `personal_groei.rapport` | 6 |
| [DAT-45](functionaliteiten/prive/dat-45-strategie.md) Strategie | 3 | `strategie_adviseur`, `strategie_document`, `strategie_vraag` | 1 |

De inventaris telt 349 tabellen ([inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md)); het verschil met 384 is niet uitgezocht `[onbekend]`. De ene `DROP TABLE` die de inventaris noemt is een tijdelijke tabel binnen één migratie (`migraties/1586-productdatabase.sql:97`, `migraties/1586-productdatabase.sql:148`).

## Schema's

| Schema | Tabellen | Gemaakt in | Groep |
|---|---|---|---|
| `public` | 345 uit migraties en `schema_migratie` | standaard; eigenaar gezet in `db.mjs:60` | DAT-08 tot en met DAT-43 en DAT-45 |
| `finance` | 6 | `migraties/941-financien.sql:7` | [DAT-20](functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| `learning` | 16 | `migraties/961-learning.sql:14` | [DAT-43](functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| `personal_fit` | 6 | `migraties/502-fit.sql:8` | [DAT-44](functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_verbouwing` | 3 | `migraties/602-verbouwing.sql:9` | [DAT-44](functionaliteiten/prive/dat-44-prive-schemas.md) |
| `personal_groei` | 9 | `migraties/605-groei.sql:9` | [DAT-44](functionaliteiten/prive/dat-44-prive-schemas.md) |

## Eenheden en vaste afspraken

| Afspraak | Vindplaats |
|---|---|
| Geld staat in hele centen als `numeric(20,0)`; de omzetting van euro naar centen staat in migratie 002 | `migraties/002-geld-en-minuten.sql:11-12`; `CLAUDE.md:65` |
| De driver geeft `numeric` als tekst terug | `db.mjs:9` |
| Uren staan in hele minuten: `duur_min` van 1 tot en met 1440 | `migraties/002-geld-en-minuten.sql:5-8` |
| Btw staat in basispunten (2100 is 21 procent), van 0 tot en met 9999 | `migraties/002-geld-en-minuten.sql:15`, `migraties/002-geld-en-minuten.sql:19` |
| Een kolom `date` komt als tekst `JJJJ-MM-DD` uit de driver, zonder verschuiving door de tijdzone | `db.mjs:9-10` |
| Tijdstippen: `timestamptz` komt in 242 migratiebestanden voor; `timestamp` zonder tijdzone in geen (zoeken op tekst) | telling over `migraties/*.sql` |
| `row_version` als teller voor gelijktijdig wijzigen: in 35 migratiebestanden | telling over `migraties/*.sql`; voorbeeld `migraties/1190-mcp-limieten.sql:15` |
| De basistabellen bewaren het ruwe record van de import in de kolom `harvest` | `migraties/001-basis.sql:2-3` |
| Het logboek van migraties: `schema_migratie` met `nr`, `naam`, `hash`, `toegepast_op` | `db.mjs:95-96` |
