# Datamodel: migraties 100 tot en met 199

**Module:** [Datamodel](../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Uit een telling over de bestanden. Maakt = `CREATE TABLE`; Wijzigt = `ALTER TABLE` op een tabel die het bestand niet zelf maakt; F = aantal `CREATE FUNCTION`; T = aantal `CREATE TRIGGER`; Vlaggen = aantal rijen voor `feature_flag`; Rechten = aantal rijen voor `rol_permissie`; Terug = er is een bestand met dezelfde naam in `migraties/terug/`.

| Migratie | Regels | Maakt | Wijzigt | F | T | Vlaggen | Rechten | Terug | Groep |
|---|---|---|---|---|---|---|---|---|---|
| `101-mail-basis.sql` | 89 | `app_users`, `mailboxes`, `mailbox_grants`, `mail_threads`, `mail_messages`, `work_items`, `thread_work_links`, `operations`, `outbox`, `audit_events` |  |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `102-mail-werkstatus.sql` | 19 |  | `work_items` |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `103-mail-integraties-bord.sql` | 49 | `integration_operations`, `mail_board_routes` |  | 1 | 1 |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `104-mail-gmail.sql` | 60 | `gmail_oauth_states`, `gmail_connections`, `gmail_sync_state`, `gmail_quarantine` | `mail_messages` |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `105-mail-v1.sql` | 64 | `mail_read_receipts`, `mail_read_tokens` | `app_users`, `gmail_sync_state`, `mail_messages` |  | 1 | 1 | 1 |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `106-mail-concepten.sql` | 68 | `mail_signatures`, `mail_drafts`, `mail_draft_revisions` |  |  | 1 |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `107-mail-werk-en-uren.sql` | 38 | `mail_thread_projects`, `mail_time_entries`, `mail_thread_linear` |  |  |  | 1 |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `108-mail-html-geen-quarantaine.sql` | 3 |  |  |  |  |  |  |  |  |
| `109-mail-index-inkomend.sql` | 2 |  |  |  |  |  |  |  |  |
| `110-mail-bakken.sql` | 49 | `mail_bak`, `mail_bak_correcties`, `mail_afzender_regels` |  |  | 1 |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `111-mail-regels.sql` | 12 | `mail_regel_stand` |  |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `112-mail-folders-sync.sql` | 16 | `mail_sync_labels` | `gmail_sync_state` |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `113-mail-weging.sql` | 21 | `mail_weging`, `mail_weging_dag` |  |  |  | 2 |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `114-mail-ai-concepten.sql` | 16 | `mail_concept_poging` | `mail_drafts`, `mail_weging_dag` |  |  | 1 |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `115-mail-archiveren.sql` | 19 | `mail_archief_ops` | `gmail_connections`, `gmail_oauth_states` |  |  | 1 |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `116-mail-gevraagd-wachten.sql` | 10 | `mail_wacht` | `mail_weging`, `mail_weging_dag` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `117-push-vraag.sql` | 24 | `push_toestel`, `push_bericht` |  |  |  | 1 |  |  | [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `118-mail-acties.sql` | 36 | `mail_actie_beleid`, `mail_actie` | `mail_weging` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `119-mail-acties-uitvoer.sql` | 12 |  | `mail_actie` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `120-mail-concept-naar-gmail.sql` | 9 |  | `mail_drafts` |  |  |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `121-mail-concept-opdracht.sql` | 18 | `mail_concept_opdracht` |  |  |  |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `122-mail-werkitem.sql` | 24 | `mail_werkitem` | `gmail_sync_state`, `mail_weging` |  |  | 1 |  |  | [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md), [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md), [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `123-mail-offerteaanvraag.sql` | 11 |  | `mail_actie`, `mail_actie_beleid` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `124-mail-afspraak-herinnering.sql` | 14 |  | `mail_concept_opdracht`, `mail_concept_poging`, `mail_werkitem` |  |  |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md), [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `125-mail-potlood.sql` | 8 |  | `mail_actie`, `mail_weging` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `126-mail-gmail-tabbladen.sql` | 8 |  |  |  |  |  |  |  |  |
| `127-mail-afspraak-van.sql` | 3 |  | `mail_weging` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `128-mail-vergeten.sql` | 6 |  | `mail_weging`, `mail_weging_dag` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `129-mail-planblok.sql` | 23 | `mail_planblok_dag` | `mail_actie`, `mail_werkitem` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md), [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| `130-mail-stil.sql` | 18 |  | `gmail_sync_state`, `mail_werkitem`, `push_bericht` |  |  | 1 |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md), [DAT-37](../functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md), [DAT-13](../functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| `131-mail-voor-hem.sql` | 4 |  | `mail_weging` |  |  |  |  |  | [DAT-36](../functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| `132-mail-bijlagen.sql` | 4 |  | `mail_messages` |  |  |  |  |  | [DAT-34](../functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| `135-mail-concepten-stapel.sql` | 27 | `mail_concept_verborgen`, `mail_concept_schaduw` | `mail_concept_poging` |  |  | 1 |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `136-mail-verstuur.sql` | 24 | `mail_verstuurd` |  |  |  |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| `137-mail-concept-verwijderd.sql` | 34 | `mail_concept_verwijderd` |  |  |  |  |  |  | [DAT-35](../functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
