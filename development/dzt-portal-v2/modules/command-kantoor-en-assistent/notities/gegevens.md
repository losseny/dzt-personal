# Notities: gegevens

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `notitie` | Eén notitie: `uuid` van het toestel, project, klant, titel (1 tot 200 tekens), tekst (hooguit 100.000 tekens), `prive`, maker, wijziger, tijden, `verwijderd_op`, `row_version`; Notion-kolommen; AI-kolommen `ai_rv`, `ai_op`, `ai_fout`, `vragen_op`; `dossier_uitkomst`; `meeting_dag`; kolommen voor Verwerken | `migraties/020-notities.sql:5`; `migraties/1004-notitie-dynamisch.sql:8-12`; `migraties/1006-notitie-verwerken.sql:4-6`; `migraties/1007-klantdossier.sql:37`; `migraties/1150-meeting-per-dag.sql:3` | geschreven door `notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notion-notities.mjs`; ook door andere modules (zie [koppelingen](koppelingen.md)) |
| `notitie_versie` | Elke vorige titel en tekst met `row_version`, wie en wanneer; alleen toevoegen (trigger) | `migraties/020-notities.sql:30`, trigger `migraties/020-notities.sql:40` | `notities.mjs:82`, `notities.mjs:111`, `notities.mjs:316` |
| `notitie_vraag` | Vragen bij een notitie met bron `ai`, `zelf` of `voorbereiding`, antwoord, wie en wanneer, `weg_op` | `migraties/1004-notitie-dynamisch.sql:17`; bron `voorbereiding` in `migraties/1005-notitie-voorbereiding.sql:4` | `notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs:150`, `notion-notities.mjs:74`; schrijven ook `dag/routes.mjs:49` |
| `notitie_todo` | Todo's uit de AI-check: sleutel, titel, deadline, uitleg, volgende stap, stand (`nieuw`, `schaduw`, `voorstel`, `gemaakt`, `nee`, `fout`), `notion_id` | `migraties/1004-notitie-dynamisch.sql:32` | `notitie-ai.mjs`, `notities.mjs:69`, `notities.mjs:172-174` |
| `notitie_mail` | Mails uit een notitie: sleutel (notitie en ontvanger), naam, adres, onderwerp, tekst, stand (`nieuw`, `voorstel`, `concept`, `geweigerd`, `fout`), `draft_id`, fout | `migraties/1006-notitie-verwerken.sql:8`; stand `voorstel` in `migraties/1044-concept-voorstel.sql:10-11` | `notitie-dossier.mjs:182`, `notitie-dossier.mjs:194-216`, `notities.mjs:118`; ook `verslag/verslag.mjs:195`, `verslag/verslag.mjs:205` |
| `dossier_item` | Een regel in het klantdossier: klant, project, soort (`afspraak`, `vraag`, `stap`, `opmerking`, `mail`), bron (`ai`, `zelf`), sleutel, tekst (3 tot 500 tekens), uitleg, wie, deadline, antwoord, stand (`open`, `beantwoord`, `voorstel`, `ja`, `nee`, `later`, `klaar`), `bron_notitie_id`, Notion-velden, `oppakker`, `werksoort`, `taak_op` | `migraties/1007-klantdossier.sql:6`; `migraties/1053-dossier-oppakker.sql:4-5`; `migraties/1280-offerte-kans-koppelen.sql:25` | `notities.mjs`, `notitie-dossier.mjs`, `notion-notities.mjs:76`; gelezen door andere modules ([inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md), regel 66) |
| `dossier_notion` | Per klant de Notion-pagina van het dossier, hash, tijd en fout | `migraties/1007-klantdossier.sql:31` | `notitie-dossier.mjs:338-357` (deel dat niet wordt aangeroepen) |
| `instelling` | `notitietodo` (`{"stand": ...}`) en `notion_notities` (`{"pagina": ...}`) | `migraties/011-facturen.sql:16`; `migraties/1004-notitie-dynamisch.sql:48` | `notitie-ai.mjs:68`, `notion-notities.mjs:61`, `notion-notities.mjs:120`, `notion-notities.mjs:131` |
| `feature_flag` | De vlaggen van [flags en instellingen](flags-en-instellingen.md) | `migraties/006-koppelingen-en-flags.sql:3` | via `vlag` (`hulp.mjs:33`) |
| `externe_ref` | Koppeling van project en klant aan een Notion-pagina | `migraties/006-koppelingen-en-flags.sql:13` | gelezen in `notion-notities.mjs:63-65` |
| `stem_notitie` | Stand van een ingesproken notitie | `migraties/1040-stemnotitie.sql:16` | gelezen in `notities.mjs:47`, `notities.mjs:122` |
| `projectnotitie` | Koppeling van een notitie aan een projectmeeting | `migraties/1148-projectnotitie.sql:5` | gelezen in `notitie-ai.mjs:94`, `notitie-dossier.mjs:233` |
| `projectstap` | Projecttaak uit een dossierstap (`dossier_item_id`) | `migraties/1046-projectsoort.sql:10`; kolom in `migraties/1056-verslag.sql:23` | geschreven in `notitie-dossier.mjs:290`; weggehaald via `notities.mjs:238-239` |
| `mail_drafts` | Het concept van een mailvoorstel (`voorstel = 'notitie'`) | `migraties/106-mail-concepten.sql:22`; kolom `voorstel` in `migraties/1044-concept-voorstel.sql:7` | `notitie-dossier.mjs:213`, gelezen in `notities.mjs:119` |
| `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users` | Mailgeschiedenis en de mailbox van de eigenaar | `migraties/101-mail-basis.sql:31`, `migraties/101-mail-basis.sql:5`, `migraties/101-mail-basis.sql:11`, `migraties/101-mail-basis.sql:1` | gelezen in `notitie-dossier.mjs:109-113`, `notitie-dossier.mjs:206-207` |
| `push_toestel` | Toestellen voor push | `migraties/117-push-vraag.sql:3` | `notitie-dossier.mjs:241-246` |
| `todo` | Kleine to-do's in PostgreSQL met de vlag `todo.postgres` | `migraties/1210-todo.sql:8` | via `maakTodoNotion` (`server.mjs:1721`); niet gelezen |
| `audit_event`, `command_receipt` | Audit en de bon per Idempotency-Key | `migraties/004-audit-en-idempotentie.sql:3`, `migraties/004-audit-en-idempotentie.sql:21` | via `audit` en de mutatielaag van de server |
| `gebruiker`, `klant`, `project` | Accounts, voornamen van het team, stamdata | `001-basis.sql` | alleen gelezen |

Eenheden en vaste afspraken:

- De `uuid` van een notitie maakt het toestel (`notities.mjs:264`, `app.js:2126`); bij een meeting of voorbereiding komt hij uit het id van de afspraak (`notities.mjs:34-40`).
- Een versie is een geheel getal `row_version`, beginnend bij 1 (`migraties/020-notities.sql:17`).
- Weghalen is een tijdstip in `verwijderd_op`, nooit een `DELETE` (`notities.mjs:325`).
- Een datum (deadline) is JJJJ-MM-DD (`notities.mjs:209`, `notitie-dossier.mjs:41`); "vandaag" is de kalenderdag in `Europe/Amsterdam` (`notitie-dossier.mjs:227`, `notitie-ai.mjs:88`).
- Een dossiersleutel is `k<klant>` of `n<notitie>`, de soort en de tekst in kleine letters met enkele spaties (`notities.mjs:211`, `notities.mjs:217`, `notitie-dossier.mjs:149`, `notitie-dossier.mjs:171`).
- Een Notion-id wordt zonder streepjes in kleine letters bewaard (`notion-notities.mjs:36`).
