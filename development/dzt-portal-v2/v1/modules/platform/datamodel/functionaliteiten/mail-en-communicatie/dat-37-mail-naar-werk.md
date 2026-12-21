# DAT-37 Mail aan werk: projecten, tickets, ketens en todo's

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De koppeling van een gesprek aan een project, een ticket of een keten, de uren uit mail, de werklijst, de koppelregel, het projectlog uit mail met voorstellen en bijlagen en de kleine todo's.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/107-mail-werk-en-uren.sql`, `migraties/122-mail-werkitem.sql`, `migraties/302-keten-mail.sql`, `migraties/1210-todo.sql`, `migraties/1345-mail-koppelregel.sql`, `migraties/1358-mail-projectlog.sql`, `migraties/1359-project-alias-doc-geinstalleerd.sql`. Later gewijzigd met ALTER TABLE in `migraties/124-mail-afspraak-herinnering.sql:5`, `migraties/129-mail-planblok.sql:14`, `migraties/130-mail-stil.sql:17`, `migraties/1098-mail-ticket.sql:5`, `migraties/1650-autovacuum-drukke-tabellen.sql:11` (per bestand de eerste regel).
- **Regels:**
  - De app-rol krijgt op `mail_koppelregel`, `mail_projectlog`, `mail_projectvoorstel` en `mail_projectbijlage` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1345-mail-koppelregel.sql:29`, `migraties/1358-mail-projectlog.sql:41`, `migraties/1359-project-alias-doc-geinstalleerd.sql:34`).
  - `todo` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:11`).
- **Gegevens:** 10 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: kantoor, ketens, klanten, locatie, mail, scripts, teambord, vandaag, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `mail_thread_projects` | `migraties/107-mail-werk-en-uren.sql:6` | `thread_id`, `project_id`, `linked_by`, `linked_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_thread_linear` | `migraties/107-mail-werk-en-uren.sql:25` | `thread_id`, `issue_id`, `identifier`, `title`, `url`, `state_name`, `state_type`, `read_at`, `linked_by` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_time_entries` | `migraties/107-mail-werk-en-uren.sql:14` | `uur_id`, `thread_id`, `actor_id`, `operation_key`, `created_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_werkitem` | `migraties/122-mail-werkitem.sql:5` | `id`, `thread_id`, `versie`, `soort`, `titel`, `samenvatting`, `stand`, `doel`, `vorige`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_koppelregel` | `migraties/1345-mail-koppelregel.sql:8` | `thread_id`, `versie`, `uitkomst`, `reden`, `project_id`, `kandidaten`, `stand`, `op` | lezen, toevoegen, wijzigen |
| `mail_projectlog` | `migraties/1358-mail-projectlog.sql:9` | `bericht_id`, `thread_id`, `project_id`, `stand`, `log_id`, `op` | lezen, toevoegen, wijzigen |
| `mail_projectvoorstel` | `migraties/1358-mail-projectlog.sql:19` | `id`, `thread_id`, `project_id`, `soort`, `tekst`, `stand`, `log_id`, `door`, `op` | lezen, toevoegen, wijzigen |
| `mail_projectbijlage` | `migraties/1359-project-alias-doc-geinstalleerd.sql:18` | `bericht_id`, `deel`, `project_id`, `stand`, `document_id`, `op` | lezen, toevoegen, wijzigen |
| `keten_mail` | `migraties/302-keten-mail.sql:4` | `thread_id`, `keten_id`, `gemaakt`, `gekoppeld_door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `todo` | `migraties/1210-todo.sql:8` | `id`, `props`, `inhoud`, `gemaakt`, `bewerkt`, `weg`, `uit_notion` | alles (lezen, toevoegen, wijzigen, wissen) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `107-mail-werk-en-uren.sql` | `migraties/107-mail-werk-en-uren.sql:1` |
| migratie `122-mail-werkitem.sql` | `migraties/122-mail-werkitem.sql:1` |
| migratie `302-keten-mail.sql` | `migraties/302-keten-mail.sql:1` |
| migratie `1210-todo.sql` | `migraties/1210-todo.sql:1` |
| migratie `1345-mail-koppelregel.sql` | `migraties/1345-mail-koppelregel.sql:1` |
| migratie `1358-mail-projectlog.sql` | `migraties/1358-mail-projectlog.sql:1` |
| migratie `1359-project-alias-doc-geinstalleerd.sql` | `migraties/1359-project-alias-doc-geinstalleerd.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
