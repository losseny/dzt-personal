# DAT-34 Mail: mailboxen, gesprekken en de koppeling met Gmail

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De gebruikers en mailboxen van de mailmodule, gesprekken en berichten, het werk per gesprek, de wachtrij van handelingen, de eigen audit van mail, de verbinding met Gmail en wat daarbij hoort.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/101-mail-basis.sql`, `migraties/103-mail-integraties-bord.sql`, `migraties/104-mail-gmail.sql`, `migraties/105-mail-v1.sql`, `migraties/112-mail-folders-sync.sql`, `migraties/115-mail-archiveren.sql`, `migraties/1405-mail-ronde.sql`. Later gewijzigd met ALTER TABLE in `migraties/102-mail-werkstatus.sql:2`, `migraties/122-mail-werkitem.sql:20`, `migraties/130-mail-stil.sql:9`, `migraties/132-mail-bijlagen.sql:4`, `migraties/1125-support-mailbox.sql:5`, `migraties/1355-mail-html.sql:3`, `migraties/1650-autovacuum-drukke-tabellen.sql:6` (per bestand de eerste regel).
- **Regels:**
  - De mailmodule heeft een eigen tabel voor gebruikers (`app_users`, met een uuid) naast `gebruiker` (`migraties/101-mail-basis.sql:1-4`) en een eigen audit (`audit_events`) naast `audit_event`.
  - `audit_events` is alleen toevoegen: een trigger weigert UPDATE en DELETE en de app-rol heeft die rechten niet (`migraties/105-mail-v1.sql:58`, `migraties/105-mail-v1.sql:62`).
  - Een mailbox heeft een aanbieder `fixture` of `gmail`; een recht op een mailbox is `reader` of `editor` (`migraties/101-mail-basis.sql:5-15`).
  - Van een rij in `integration_operations` mogen de velden van de identiteit niet veranderen (`migraties/103-mail-integraties-bord.sql:25-38`). De tabel heeft in de inventaris geen gebruik in de code.
  - `mail_threads` en `mail_messages` hebben een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:6-7`).
  - De migraties 101 tot en met 104 zijn volgens `CLAUDE.md:430` de vier migraties van het mailpakket; hun namen van tabellen en kolommen zijn Engels.
- **Gegevens:** 21 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), amex, care, dag, groei, inkoop, kantoor, ketens, klanten, learning, locatie, mail, ontvangst, orders, payroll, po, regels, salesapp, scherm, scripts, seizoen, teambord, urenapp, vandaag, verslag, voortgang, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/101-mail-basis.sql:1-16`; `migraties/103-mail-integraties-bord.sql:22-40`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `app_users` | `migraties/101-mail-basis.sql:1` | `id`, `name` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mailboxes` | `migraties/101-mail-basis.sql:5` | `id`, `address`, `provider`, `created_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mailbox_grants` | `migraties/101-mail-basis.sql:11` | `mailbox_id`, `user_id`, `role` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_threads` | `migraties/101-mail-basis.sql:17` | `id`, `mailbox_id`, `provider_thread_id`, `subject`, `content_version`, `reviewed_version`, `disposition`, `updated_at`, `UNIQUE(mailbox_id,provider_thread_id)`, `UNIQUE(id,mailbox_id)` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_messages` | `migraties/101-mail-basis.sql:31` | `id`, `mailbox_id`, `thread_id`, `provider_message_id`, `sender`, `body_plain`, `received_at`, `UNIQUE(mailbox_id,provider_message_id)` | alles (lezen, toevoegen, wijzigen, wissen) |
| `work_items` | `migraties/101-mail-basis.sql:42` | `id`, `created_by`, `title`, `kind`, `target`, `state`, `external_id`, `due_date`, `created_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `thread_work_links` | `migraties/101-mail-basis.sql:58` | `thread_id`, `work_item_id`, `created_by` | alles (lezen, toevoegen, wijzigen, wissen) |
| `operations` | `migraties/101-mail-basis.sql:63` | `actor_id`, `operation_key`, `request_hash`, `response`, `created_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `outbox` | `migraties/101-mail-basis.sql:71` | `id`, `work_item_id`, `target`, `event_type`, `state`, `created_at`, `UNIQUE(work_item_id,event_type)` | alles (lezen, toevoegen, wijzigen, wissen) |
| `audit_events` | `migraties/101-mail-basis.sql:80` | `id`, `actor_id`, `action`, `object_id`, `created_at` | lezen, toevoegen |
| `integration_operations` | `migraties/103-mail-integraties-bord.sql:1` | `id`, `actor_id`, `operation_key`, `target`, `action`, `payload`, `payload_hash`, `source_thread_id`, `state`, `phase`, `external_id`, `result`, `error_code`, `attempts`, `available_at`, `lease_token`, `lease_until`, `created_at`, `updated_at`, `UNIQUE(actor_id,operation_key)`, `CHECK(state<>'confirmed'` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_board_routes` | `migraties/103-mail-integraties-bord.sql:39` | `actor_id`, `thread_id`, `lane_override`, `planned_date`, `priority`, `version`, `content_version`, `updated_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `gmail_connections` | `migraties/104-mail-gmail.sql:15` | `mailbox_id`, `connected_by`, `verified_address`, `status`, `refresh_token_ciphertext`, `scope`, `generation`, `connected_at`, `updated_at`, `last_error_code` | alles (lezen, toevoegen, wijzigen, wissen) |
| `gmail_oauth_states` | `migraties/104-mail-gmail.sql:2` | `state_hash`, `actor_id`, `mailbox_id`, `session_hash`, `expected_address`, `expected_generation`, `verifier_ciphertext`, `expires_at`, `consumed_at`, `created_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `gmail_quarantine` | `migraties/104-mail-gmail.sql:47` | `mailbox_id`, `provider_message_id`, `reason_code`, `first_seen_at`, `last_seen_at`, `occurrence_count` | alles (lezen, toevoegen, wijzigen, wissen) |
| `gmail_sync_state` | `migraties/104-mail-gmail.sql:29` | `mailbox_id`, `mode`, `history_id`, `full_history_id`, `full_run`, `page_token`, `pending_page`, `pending_offset`, `lease_token`, `lease_until`, `last_success_at`, `last_error_code` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_read_receipts` | `migraties/105-mail-v1.sql:27` | `actor_id`, `message_id`, `read_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_read_tokens` | `migraties/105-mail-v1.sql:34` | `id`, `actor_id`, `thread_id`, `generation`, `message_ids`, `expires_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_sync_labels` | `migraties/112-mail-folders-sync.sql:4` | `mailbox_id`, `label_id`, `naam`, `gekozen_door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_archief_ops` | `migraties/115-mail-archiveren.sql:6` | `id`, `actor_id`, `thread_id`, `actie`, `message_ids`, `status`, `code`, `op`, `klaar_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_ronde_log` | `migraties/1405-mail-ronde.sql:5` | `tijdvak`, `stand`, `begin`, `einde`, `status`, `tel`, `taken` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `audit_events_alleen_toevoegen` | `audit_events` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/105-mail-v1.sql:58` |
| `dzt_operation_identity_guard` | `integration_operations` | BEFORE UPDATE | `dzt_operation_identity_immutable` | `migraties/103-mail-integraties-bord.sql:37` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `mail_messages_inbound_version` | `mail_messages` | `migraties/105-mail-v1.sql:23` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| functie `dzt_operation_identity_immutable` (elke definitie; de laatste geldt) | `migraties/103-mail-integraties-bord.sql:25` |
| migratie `101-mail-basis.sql` | `migraties/101-mail-basis.sql:1` |
| migratie `103-mail-integraties-bord.sql` | `migraties/103-mail-integraties-bord.sql:1` |
| migratie `104-mail-gmail.sql` | `migraties/104-mail-gmail.sql:1` |
| migratie `105-mail-v1.sql` | `migraties/105-mail-v1.sql:1` |
| migratie `112-mail-folders-sync.sql` | `migraties/112-mail-folders-sync.sql:1` |
| migratie `115-mail-archiveren.sql` | `migraties/115-mail-archiveren.sql:1` |
| migratie `1405-mail-ronde.sql` | `migraties/1405-mail-ronde.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
