# Datamodel: flags en instellingen

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Het mechanisme van de migraties heeft zelf geen vlag in `feature_flag`. De vlaggen van het portaal worden wel door migraties gezet: 103 migratiebestanden voegen rijen toe aan `feature_flag` (telling). De tabel staat bij [DAT-11](functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md); alle sleutels met beginwaarde staan in [inventaris/vlaggen.md](../../../inventaris/vlaggen.md).

## Instellingen en vaste grenzen

| Sleutel of grens | Wat hij doet | Waarde in de code | Vindplaats |
|---|---|---|---|
| `UREN_PG` | Verbindingsstring voor de app-rol; als hij gezet is wordt de geheimenopslag niet gelezen | geen beginwaarde | `db.mjs:17-19` |
| `UREN_PG_EIGENAAR` | Hetzelfde voor de eigenaar-rol | geen beginwaarde | `db.mjs:17` |
| `UREN_TOETS_SJABLOON` | `uit` geeft een lege toetsdatabase in plaats van een kopie van het sjabloon | niet gezet | `toetsdb.mjs:94` |
| `terug_vanaf` | Boven dit nummer eist de bouwpoort een terugscript of `-- geen-terug:` | 1659 | `bouwpoort.json:2`, `bouwpoort.mjs:29` |
| Patroon van de bestandsnaam | Welke bestanden een migratie zijn | `^\d{3,4}-[a-z0-9-]+\.sql$` | `db.mjs:45`, `bouwpoort.mjs:15` |
| Database en poort in productie | Waar `openDb` heen gaat zonder variabele | `127.0.0.1`, 5432, database `dzt_uren` | `db.mjs:26` |
| Pool van de app-rol | Aantal verbindingen | 5 als standaard; de server vraagt 15; in een toetscluster altijd 5 | `db.mjs:16`, `db.mjs:18-19`, `server.mjs:1707` |
| Wachten op een verbinding | Daarna een fout | 10000 milliseconden | `db.mjs:19`, `db.mjs:26` |
| Verbindingen open houden | Een vrije verbinding wordt niet gesloten | `idleTimeoutMillis: 0` | `db.mjs:23-26` |
| `statement_timeout` | Grens per statement, alleen voor de app-rol | 120000 | `db.mjs:31` |
| Advisory lock van de migraties | Eén ronde tegelijk | `hashtext('schema_migratie')` | `db.mjs:94` |
| Autovacuum per tabel | Voor negen tabellen een eigen drempel | 0.02 voor vacuum en analyze | `migraties/1650-autovacuum-drukke-tabellen.sql:6-14` |
| Namen van de geheimen | Waar de wachtwoorden van de twee rollen staan | `postgres` en `postgres-eigenaar` (waarden niet overgenomen) | `db.mjs:20`, `setup.mjs:37` |

Instellingen per transactie die de database leest (`app.import`, `dzt.ik` en andere) staan in [regels-en-grenzen/instellingen-per-transactie.md](regels-en-grenzen/instellingen-per-transactie.md).

Op het toestel bewaart deze module niets.
