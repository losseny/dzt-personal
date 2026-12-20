# DAT-13 Push en meldingen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De toestellen die pushmeldingen krijgen, de berichten en de tabellen die bijhouden wat er op een dag al gemeld is.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/117-push-vraag.sql`, `migraties/501-meldingen.sql`, `migraties/511-bundels.sql`, `migraties/513-push-vertrek.sql`. Later gewijzigd met ALTER TABLE in `migraties/130-mail-stil.sql:3`, `migraties/503-fit-coach.sql:4`, `migraties/512-bundels-nacht.sql:4`, `migraties/997-learning-push.sql:5`, `migraties/998-uren-herinnering.sql:6`, `migraties/1087-seizoen-push.sql:5`, `migraties/1121-werk-push.sql:7` (per bestand de eerste regel).
- **Regels:** alleen wat de tabellen hieronder tonen (rechten, triggers, unieke indexen); de migraties van deze groep zijn niet verder gelezen.
- **Gegevens:** 5 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), fit, groei, kantoor, learning, locatie, mail, meldingen, ontvangst, regels, scripts, seizoen, teambord, urenapp, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `push_toestel` | `migraties/117-push-vraag.sql:3` | `id`, `actor_id`, `endpoint`, `p256dh`, `auth`, `naam`, `gemaakt`, `laatst_ok`, `verlopen` | alles (lezen, toevoegen, wijzigen, wissen) |
| `push_bericht` | `migraties/117-push-vraag.sql:14` | `actor_id`, `thread_id`, `versie`, `soort`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `push_dag` | `migraties/501-meldingen.sql:4` | `actor_id`, `dag`, `soort`, `stand`, `toestellen`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `push_urgent` | `migraties/511-bundels.sql:11` | `actor_id`, `sleutel`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `push_vertrek` | `migraties/513-push-vertrek.sql:8` | `actor_id`, `sleutel`, `dag`, `stand`, `gepland`, `reistijd`, `bron`, `live`, `file_min`, `druk`, `op`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `117-push-vraag.sql` | `migraties/117-push-vraag.sql:1` |
| migratie `501-meldingen.sql` | `migraties/501-meldingen.sql:1` |
| migratie `511-bundels.sql` | `migraties/511-bundels.sql:1` |
| migratie `513-push-vertrek.sql` | `migraties/513-push-vertrek.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
