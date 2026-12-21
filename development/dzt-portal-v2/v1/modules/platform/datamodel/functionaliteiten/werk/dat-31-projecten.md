# DAT-31 Projecten: fases, taken en log

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De fases en taken (projectstap) van een project met hun opmerkingen, relaties en archief, de voorstellen van de assistent, de uitwisseling met Notion, partners, notities, het projectlog, de automatische uitvoerdatum, de map in Drive en de modus van het teambord.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1020-werk.sql`, `migraties/1046-projectsoort.sql`, `migraties/1047-projectvoorstel.sql`, `migraties/1055-projecttaken-notion.sql`, `migraties/1057-projecttaak-opmerking.sql`, `migraties/1139-partner.sql`, `migraties/1148-projectnotitie.sql`, `migraties/1151-projectstap-enige-taak.sql`, `migraties/1192-projectlog.sql`, `migraties/1331-project-auto.sql`, `migraties/1380-teambord-modus.sql`, `migraties/1400-project-docmap.sql`. Later gewijzigd met ALTER TABLE in `migraties/1054-projecttaken.sql:5`, `migraties/1056-verslag.sql:23`, `migraties/1146-projectstap-bespreken.sql:4`, `migraties/1147-projectstap-bespreektekst.sql:3`, `migraties/1149-projectmeeting.sql:5`, `migraties/1150-meeting-per-dag.sql:6`, `migraties/1164-projectstap-nummer-wacht-tags.sql:4`, `migraties/1175-projecttaak-extern.sql:5`, `migraties/1180-projectstap-notion-laatst.sql:3`, `migraties/1190-mcp-limieten.sql:17`, `migraties/1193-offline-ontvangen.sql:7`, `migraties/1222-mijn-gesprek.sql:12`, `migraties/1241-projectlog-rapport.sql:4`, `migraties/1281-fase-verhuist-mee.sql:5`, `migraties/1358-mail-projectlog.sql:6` (per bestand de eerste regel).
- **Regels:**
  - Een fase heeft per project een uniek nummer van 1 tot en met 99; `af_op` en `af_door` zijn altijd allebei gevuld of allebei leeg (`migraties/1020-werk.sql:13-27`).
  - Een projecttaak zonder sleutel krijgt bij toevoegen een nummer `PRO-<n>` uit de reeks `projectstap_pro`; een nummer dat al bestaat bij een taak, een ticket of een oude sleutel wordt overgeslagen (`migraties/1164-projectstap-nummer-wacht-tags.sql:18-36`).
  - Een taak op iemands naam en een opmerking bij een taak geven een regel in de inbox (`migraties/1080-inbox.sql:50-58`, `migraties/1080-inbox.sql:80-92`). De functies zijn later vervangen (`migraties/1222-mijn-gesprek.sql:49`, `migraties/1254-inbox-taak-open.sql:5-20`).
  - Een opmerking bij een projecttaak is 1 tot en met 20.000 tekens (`migraties/1190-mcp-limieten.sql:17-18`).
  - De app-rol krijgt op `projectstap`, `projectvoorstel`, `projectstap_opmerking`, `project_partner`, `projectnotitie`, `projectstap_relatie` en `project_log` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1046-projectsoort.sql:30`, `migraties/1047-projectvoorstel.sql:26`, `migraties/1057-projecttaak-opmerking.sql:19`, `migraties/1139-partner.sql:18`, `migraties/1148-projectnotitie.sql:20`, `migraties/1151-projectstap-enige-taak.sql:28`, `migraties/1192-projectlog.sql:29`).
  - Een fase over de streefdatum wordt gemeld door de functie `inbox_fases_laat` (`migraties/1105-inbox-breed.sql:113-118`), die een achtergrondtaak elk uur aanroept (`server.mjs:2219`).
- **Gegevens:** 13 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), docmap, documenten, eigentodo, hr, inbox, inkooporder, klanten, klantportaal, licentie, mail, ontvangst, oplevering, orders, scripts, teambord, urenapp, urenmcp, vandaag, verslag, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1020-werk.sql:1-32`; `migraties/1164-projectstap-nummer-wacht-tags.sql:16-40`; `migraties/1105-inbox-breed.sql:109-118`; `migraties/1190-mcp-limieten.sql:1-23`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `projectfase` | `migraties/1020-werk.sql:13` | `id`, `project_id`, `nr`, `naam`, `doel`, `streefdatum`, `af_op`, `af_door`, `linear_id`, `row_version` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectstap` | `migraties/1046-projectsoort.sql:10` | `id`, `project_id`, `fase_id`, `nr`, `tekst`, `zie`, `bron`, `template`, `af_op`, `af_door`, `row_version` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectstap_weg` | `migraties/1055-projecttaken-notion.sql:31` | `notion_id`, `weg_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectstap_opmerking` | `migraties/1057-projecttaak-opmerking.sql:5` | `id`, `stap_id`, `door`, `tekst`, `op` | lezen, toevoegen |
| `projectstap_relatie` | `migraties/1151-projectstap-enige-taak.sql:12` | `van_id`, `naar_id`, `soort` | lezen, toevoegen, wissen |
| `projectvoorstel` | `migraties/1047-projectvoorstel.sql:5` | `id`, `project_id`, `soort`, `fase_id`, `tekst`, `reden`, `aantal`, `stand`, `gemaakt`, `gemaakt_door`, `besloten_door`, `besloten_op` | lezen, toevoegen, wijzigen |
| `projecttaak_notion` | `migraties/1055-projecttaken-notion.sql:37` | `id`, `bron`, `cursor` | alles (lezen, toevoegen, wijzigen, wissen) |
| `project_partner` | `migraties/1139-partner.sql:8` | `project_id`, `gebruiker_id`, `door`, `sinds` | lezen, toevoegen, wissen |
| `projectnotitie` | `migraties/1148-projectnotitie.sql:5` | `id`, `project_id`, `tekst`, `door`, `gemaakt`, `status`, `voorstellen`, `verwerkt`, `fout_code` | lezen, toevoegen, wijzigen |
| `project_log` | `migraties/1192-projectlog.sql:7` | `id`, `project_id`, `soort`, `tekst`, `datum`, `taak_id`, `ticket_id`, `document_id`, `gmail_draft_id`, `gmail_thread_id`, `bron`, `extern_id`, `door`, `via_claude`, `gemaakt` | lezen, toevoegen, wijzigen van een lijst kolommen |
| `project_auto` | `migraties/1331-project-auto.sql:9` | `id`, `project_id`, `veld`, `waarde`, `bron_event`, `sleutel`, `stand`, `kandidaten`, `gemaakt`, `gewijzigd`, `door` | alles (lezen, toevoegen, wijzigen, wissen) |
| `project_docmap` | `migraties/1400-project-docmap.sql:4` | `project_id`, `stand`, `map_id`, `fout`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `teambord_modus` | `migraties/1380-teambord-modus.sql:6` | `gebruiker_id`, `modus`, `van`, `tot`, `bron`, `dringend` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `projectstap_inbox` | `projectstap` | AFTER INSERT OR UPDATE OF toegewezen_aan | `projectstap_inbox` | `migraties/1080-inbox.sql:58` |
| `projectstap_wacht_inbox` | `projectstap` | AFTER UPDATE OF status | `projectstap_wacht_inbox` | `migraties/1105-inbox-breed.sql:83` |
| `projectstap_nummer` | `projectstap` | BEFORE INSERT | `projectstap_nummer` | `migraties/1164-projectstap-nummer-wacht-tags.sql:36` |
| `projectstap_opmerking_inbox` | `projectstap_opmerking` | AFTER INSERT | `projectstap_opmerking_inbox` | `migraties/1080-inbox.sql:92` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `projectstap_extern` | `projectstap` | `migraties/1175-projecttaak-extern.sql:12` |
| `project_log_extern` | `project_log` | `migraties/1192-projectlog.sql:25` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `projectstap_inbox` (elke definitie; de laatste geldt) | `migraties/1080-inbox.sql:50`, `migraties/1254-inbox-taak-open.sql:5` |
| functie `projectstap_nummer` (elke definitie; de laatste geldt) | `migraties/1164-projectstap-nummer-wacht-tags.sql:26` |
| functie `projectstap_opmerking_inbox` (elke definitie; de laatste geldt) | `migraties/1080-inbox.sql:80`, `migraties/1222-mijn-gesprek.sql:49`, `migraties/1254-inbox-taak-open.sql:20` |
| functie `projectstap_wacht_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:78`, `migraties/1254-inbox-taak-open.sql:14` |
| migratie `1020-werk.sql` | `migraties/1020-werk.sql:1` |
| migratie `1046-projectsoort.sql` | `migraties/1046-projectsoort.sql:1` |
| migratie `1047-projectvoorstel.sql` | `migraties/1047-projectvoorstel.sql:1` |
| migratie `1055-projecttaken-notion.sql` | `migraties/1055-projecttaken-notion.sql:1` |
| migratie `1057-projecttaak-opmerking.sql` | `migraties/1057-projecttaak-opmerking.sql:1` |
| migratie `1139-partner.sql` | `migraties/1139-partner.sql:1` |
| migratie `1148-projectnotitie.sql` | `migraties/1148-projectnotitie.sql:1` |
| migratie `1151-projectstap-enige-taak.sql` | `migraties/1151-projectstap-enige-taak.sql:1` |
| migratie `1192-projectlog.sql` | `migraties/1192-projectlog.sql:1` |
| migratie `1331-project-auto.sql` | `migraties/1331-project-auto.sql:1` |
| migratie `1380-teambord-modus.sql` | `migraties/1380-teambord-modus.sql:1` |
| migratie `1400-project-docmap.sql` | `migraties/1400-project-docmap.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
