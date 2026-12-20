# DAT-36 Mail: bakken, weging, regels en acties

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De bak van een gesprek met de correcties, de regels per afzender, de vaste regels en de regeltabel, de weging door een model, gevraagd en wachten, de mailacties met hun beleid, het filter, de samenvatting en het werkblok in de agenda.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/110-mail-bakken.sql`, `migraties/111-mail-regels.sql`, `migraties/113-mail-weging.sql`, `migraties/116-mail-gevraagd-wachten.sql`, `migraties/118-mail-acties.sql`, `migraties/129-mail-planblok.sql`, `migraties/1041-mail-regeltabel.sql`, `migraties/1360-mail-filter.sql`, `migraties/1361-mail-samenvatting.sql`, `migraties/1577-mail-zuinig.sql`. Later gewijzigd met ALTER TABLE in `migraties/114-mail-ai-concepten.sql:14`, `migraties/119-mail-acties-uitvoer.sql:3`, `migraties/122-mail-werkitem.sql:22`, `migraties/123-mail-offerteaanvraag.sql:8`, `migraties/125-mail-potlood.sql:4`, `migraties/127-mail-afspraak-van.sql:3`, `migraties/128-mail-vergeten.sql:5`, `migraties/131-mail-voor-hem.sql:4`, `migraties/510-offertedossier.sql:28`, `migraties/599-mail-potlood-beleid.sql:5`, `migraties/600-mail-planblok-beleid.sql:3`, `migraties/606-offertewijziging.sql:7`, `migraties/983-notion-producten.sql:17`, `migraties/1059-inkoopfactuur.sql:34`, `migraties/1136-po.sql:27`, `migraties/1157-orders-inkoopstatus.sql:18`, `migraties/1260-ontvangst.sql:31`, `migraties/1270-reiskosten-buitenland.sql:55`, `migraties/1345-mail-koppelregel.sql:21`, `migraties/1358-mail-projectlog.sql:32`, `migraties/1359-project-alias-doc-geinstalleerd.sql:27`, `migraties/1650-autovacuum-drukke-tabellen.sql:8` (per bestand de eerste regel).
- **Regels:**
  - `mail_bak_correcties` is alleen toevoegen: een trigger weigert UPDATE en DELETE en de app-rol heeft die rechten niet (`migraties/110-mail-bakken.sql:32`, `migraties/110-mail-bakken.sql:47`).
  - De app-rol kan `mail_actie_beleid` alleen lezen (`migraties/118-mail-acties.sql:35-36`). Het beleid per mailactie verandert dus via een migratie of via de eigenaar-rol; twee migraties voegen zo een beleidssleutel toe en bouwen de CHECK op de sleutel opnieuw op uit de rijen die er al staan (`migraties/599-mail-potlood-beleid.sql:5-10`, `migraties/600-mail-planblok-beleid.sql:3-8`).
  - De app-rol krijgt op `mail_filter`, `mail_samenvatting` en `mail_afzender_schaduw` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1360-mail-filter.sql:14`, `migraties/1361-mail-samenvatting.sql:16`, `migraties/1577-mail-zuinig.sql:37`).
  - `mail_regel_stand` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:8`).
- **Gegevens:** 15 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), dag, inkoop, kantoor, ketens, klanten, licentie, mail, meldingen, opvolgen, orders, po, salesapp, scripts, vandaag, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `mail_bak` | `migraties/110-mail-bakken.sql:6` | `actor_id`, `thread_id`, `bak`, `urgent`, `bron`, `reden`, `klaar_versie`, `klaar_op`, `updated_at` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_bak_correcties` | `migraties/110-mail-bakken.sql:20` | `id`, `actor_id`, `thread_id`, `afzender`, `van_bak`, `van_bron`, `naar_bak`, `urgent`, `op` | lezen, toevoegen |
| `mail_afzender_regels` | `migraties/110-mail-bakken.sql:35` | `actor_id`, `afzender`, `bak`, `bron`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_afzender_schaduw` | `migraties/1577-mail-zuinig.sql:22` | `thread_id`, `versie`, `bak`, `model_bak`, `model_werk`, `op` | lezen, toevoegen |
| `mail_regel_stand` | `migraties/111-mail-regels.sql:3` | `thread_id`, `versie`, `poort`, `reden`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_regel` | `migraties/1041-mail-regeltabel.sql:5` | `id`, `volgorde`, `naam`, `aan`, `van_domein`, `van_adres`, `onderwerp_bevat`, `bijlage`, `uitkomst`, `stand`, `gemaakt_door`, `gemaakt_op`, `gewijzigd_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_regel_treffer` | `migraties/1041-mail-regeltabel.sql:23` | `regel_id`, `thread_id`, `versie`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_weging` | `migraties/113-mail-weging.sql:3` | `thread_id`, `versie`, `bak`, `urgent`, `reden`, `keuring`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_weging_dag` | `migraties/113-mail-weging.sql:13` | `dag`, `aanroepen`, `threads`, `fouten` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_wacht` | `migraties/116-mail-gevraagd-wachten.sql:4` | `thread_id`, `op`, `reden`, `gevraagd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_actie` | `migraties/118-mail-acties.sql:19` | `id`, `thread_id`, `soort`, `sleutel`, `doen`, `reden`, `stand`, `domein`, `deadline`, `datum`, `titel`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mail_actie_beleid` | `migraties/118-mail-acties.sql:12` | `sleutel`, `stand` | lezen |
| `mail_filter` | `migraties/1360-mail-filter.sql:5` | `thread_id`, `versie`, `bak`, `reden`, `op` | lezen, toevoegen, wijzigen |
| `mail_samenvatting` | `migraties/1361-mail-samenvatting.sql:5` | `bericht_id`, `thread_id`, `stand`, `tekst`, `op` | lezen, toevoegen |
| `mail_planblok_dag` | `migraties/129-mail-planblok.sql:16` | `gebruiker_id`, `dag`, `code`, `titel`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `mail_bak_correcties_alleen_toevoegen` | `mail_bak_correcties` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/110-mail-bakken.sql:32` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| migratie `110-mail-bakken.sql` | `migraties/110-mail-bakken.sql:1` |
| migratie `111-mail-regels.sql` | `migraties/111-mail-regels.sql:1` |
| migratie `113-mail-weging.sql` | `migraties/113-mail-weging.sql:1` |
| migratie `116-mail-gevraagd-wachten.sql` | `migraties/116-mail-gevraagd-wachten.sql:1` |
| migratie `118-mail-acties.sql` | `migraties/118-mail-acties.sql:1` |
| migratie `129-mail-planblok.sql` | `migraties/129-mail-planblok.sql:1` |
| migratie `1041-mail-regeltabel.sql` | `migraties/1041-mail-regeltabel.sql:1` |
| migratie `1360-mail-filter.sql` | `migraties/1360-mail-filter.sql:1` |
| migratie `1361-mail-samenvatting.sql` | `migraties/1361-mail-samenvatting.sql:1` |
| migratie `1577-mail-zuinig.sql` | `migraties/1577-mail-zuinig.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
