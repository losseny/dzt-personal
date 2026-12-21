# Mail naar werk: gegevens

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Eigen tabellen van deze module:

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `mail_ronde_log` | Eén rij per tijdvak van de mailronde: stand, begin, einde, status, tellingen en de gekozen taken (alleen ids en codes) | `migraties/1405-mail-ronde.sql:5` | `mail/mailronde.mjs` |
| `mail_koppelregel` | Per gesprek wat de koppelregel vond: versie, uitkomst, reden, project, kandidaten, stand (`schaduw`, `gekoppeld`, `ongedaan`, `beantwoord`) | `migraties/1345-mail-koppelregel.sql:8` | `mail/koppelregel.mjs`, `mail/mailronde.mjs` (lezen); ook `klanten/nieuw.mjs`, `werk/projecten.mjs`, `scripts/mail.mjs` |
| `mail_projectlog` | Per bericht de stand van de mailregel (`schaduw`, `geschreven`, `ongedaan`) en het log-id | `migraties/1358-mail-projectlog.sql:9` | `mail/projectlog-regel.mjs` |
| `mail_projectvoorstel` | Voorstellen van Werk project bij: soort, tekst, stand (`open`, `ja`, `nee`), log-id, door | `migraties/1358-mail-projectlog.sql:19` | `mail/projectvoorstel.mjs` |
| `mail_projectbijlage` | Per bericht en bijlagedeel de stand (`schaduw`, `geschreven`, `overgeslagen`, `fout`) en het document | `migraties/1359-project-alias-doc-geinstalleerd.sql:18` | `mail/projectbijlage.mjs` |
| `mail_planblok_dag` | Per gebruiker en dag waarom die dag niet gepland werd | `migraties/129-mail-planblok.sql:16` | `mail/planblok.mjs`; ook `meldingen/bundel.mjs` |
| `todo` | Kleine to-do's in de vorm van Notion (`props`), met inhoud, gemaakt, bewerkt, `weg`, `uit_notion` | `migraties/1210-todo.sql:8` | `mail/todo-db.mjs`, `mail/mailronde.mjs` (lezen); ook `locatie/herinnering.mjs`, `teambord/routes.mjs` |

Kolommen die deze module aan andere tabellen toevoegde:

| Tabel en kolom | Wat | Migratie |
|---|---|---|
| `mail_thread_projects.bron` | Wie koppelde: `mens` of `regel` | `migraties/1345-mail-koppelregel.sql:5` |
| `project_log.alleen_eigenaar`, `project_log.weg` | Alleen voor de eigenaar zichtbaar; verborgen na Ongedaan | `migraties/1358-mail-projectlog.sql:6-7` |
| `project.alias` | Vaste aliassen van een project voor de koppelregel, hooguit tien | `migraties/1359-project-alias-doc-geinstalleerd.sql:5-6` |
| `documenten.herkomst` | "uit de mail van …, datum" bij een bijlage | `migraties/1359-project-alias-doc-geinstalleerd.sql:17` |
| `mail_actie.van`, `tot`, `minuten`, `gezien_min`, `markering` | Het slot van een werkblok, de duur en de geleerde duur | `migraties/129-mail-planblok.sql:6-12` |
| `mail_werkitem.minuten` | De geschatte duur van een Doen-item (15, 30, 60, 120 of 240) | `migraties/129-mail-planblok.sql:14` |

Tabellen van andere modules die deze module leest of schrijft:

| Tabel | Gemaakt in | Wat deze module ermee doet |
|---|---|---|
| `projectstap` | `1046-projectsoort.sql`; unieke index op `extern_bron, extern_id` in `migraties/1175-projecttaak-extern.sql:12` | schrijven (mailronde), verplaatsen, lezen |
| `project` | `001-basis.sql` | lezen; `row_version` ophogen |
| `project_log` | `1192-projectlog.sql`; unieke index op `bron, extern_id` op regel 25 | schrijven (mailregel, mailvoorstel), `weg` zetten |
| `documenten` | `1191-documenten.sql` | schrijven (bijlage) |
| `mail_thread_projects` | `107-mail-werk-en-uren.sql` | lezen; schrijven door de koppelregel |
| `mail_actie`, `mail_actie_beleid` | `118-mail-acties.sql` | lezen en schrijven (werkblok, uitvoerder); beleid lezen |
| `mail_threads`, `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users` | `101-mail-basis.sql` | lezen |
| `mail_weging`, `mail_weging_dag` | `113-mail-weging.sql` | lezen. Het ophogen van `mail_weging_dag.concepten` door de offertewijziging hoort sinds 21 december 2026 bij mail-weging-en-concepten (`mail/offertewijziging.mjs:236`) |
| `mail_werkitem` | `122-mail-werkitem.sql` | lezen |
| `mail_bak`, `mail_bak_correcties`, `mail_afzender_regels` | `110-mail-bakken.sql` | lezen (werkblok, potlood) |
| `mail_drafts` | `106-mail-concepten.sql` | `voorstel` zetten, lezen bij Ongedaan |
| `gmail_connections` | `104-mail-gmail.sql` | lezen (bijlage) |
| `gebruiker`, `klant`, `offerte` | `001-basis.sql` | lezen |
| `gebruiker_vertrekadres` | `024-vertrekadres.sql` | lezen (reistijd) |
| `offerte_inkoop` | `510-offertedossier.sql` | lezen (inkoopgesprek) |
| `inkoopfactuur` | `1059-inkoopfactuur.sql` | lezen (koppelregel) |
| `po_order` | `1136-po.sql` | lezen (koppelregel) |
| `werk_mail`, `werkitem` | `1127-werk-intake.sql`, `1020-werk.sql` | lezen (ontdubbelen, koppelregel); een ticket via `maakTicket` |
| `mail_thread_linear` | `107-mail-werk-en-uren.sql` | lezen (koppelregel) |
| `externe_ref`, `feature_flag` | `006-koppelingen-en-flags.sql` | lezen; `feature_flag` zetten via de opdrachtregels |
| `audit_event` | `004-audit-en-idempotentie.sql` | schrijven via `audit` |

Eenheden en vaste afspraken:

- Tijden in Amsterdamse tijd: het tijdvak (`mail/mailronde.mjs:35-37`), de datum van een logregel (`mail/projectlog-regel.mjs:9`, `mail/projectvoorstel.mjs:13`), de werkdag van een werkblok (`mail/planblok.mjs:135`).
- Duur in minuten: `mail_actie.minuten` 15 tot 240, `gezien_min` 1 tot 1440 (`migraties/129-mail-planblok.sql:9-10`).
- Grootte van een bijlage in KB in de metadata, de grens in bytes na het ophalen (`mail/projectbijlage.mjs:10`, `mail/projectbijlage.mjs:37`, `mail/projectbijlage.mjs:57`).
- Prioriteit van een taak uit de mailronde: 1 urgent, 2 hoog, 3 normaal (`mail/mailronde.mjs:25`).
- Een tijdvak is `JJJJ-MM-DDTUU` (`migraties/1405-mail-ronde.sql:6`).
- Geen mailinhoud in eigen tabellen: `mail_ronde_log`, `mail_koppelregel` en `mail_projectlog` houden alleen ids, codes en tellingen (`migraties/1405-mail-ronde.sql:3`, `migraties/1345-mail-koppelregel.sql:7`). `mail_projectvoorstel.tekst` houdt wel de voorgestelde regel (`migraties/1358-mail-projectlog.sql:24`).
