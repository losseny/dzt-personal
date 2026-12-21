# DAT-05 Twee databaserollen, de overname en de standaardrechten

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De database heeft twee rollen. `dzt_uren_eigenaar` bezit de database en de tabellen en draait migraties en imports. `dzt_uren` is de app: geen eigenaar, met rechten die de migraties uitdelen. Het inrichten maakt beide rollen en de database en zet alles wat van de app-rol was over naar de eigenaar-rol.
- **Stand in v1:** aan (`db.mjs:16-27`, `setup.mjs:37-63`, `migraties/007-rechten-runtime-rol.sql:4-17`). Welke rechten de rollen in productie hebben is `[onbekend]`.
- **Wie:** het inrichten vraagt het wachtwoord van de superuser `postgres` (`setup.mjs:32-33`) en staat achter het strenge productieslot (`setup.mjs:17`).
- **Schermen:** geen scherm; de opdracht `npm run setup` (`package.json:7`).
- **Routes, functie of taak:** geen route. `openDb({ rol })` (`db.mjs:16-27`), `neemOver(su)` (`db.mjs:56-61`), `setup.mjs` (helemaal), migratie `007-rechten-runtime-rol.sql`.
- **Regels:**
  - `openDb` kiest de rol: `runtime` is `dzt_uren`, `eigenaar` is `dzt_uren_eigenaar`; het wachtwoord komt uit de geheimenopslag onder de namen `postgres` en `postgres-eigenaar` (`db.mjs:20-22`). Met `UREN_PG` of `UREN_PG_EIGENAAR` gaat de verbinding naar de database uit die variabele en wordt de opslag niet gelezen (`db.mjs:17-19`).
  - De app-rol krijgt `statement_timeout` 120000; de eigenaar-rol niet (`db.mjs:29-31`).
  - Beide rollen worden gemaakt of bijgewerkt met `LOGIN NOSUPERUSER NOBYPASSRLS` en een nieuw willekeurig wachtwoord (`setup.mjs:38`, `setup.mjs:46`). Eerst gaat het geheim de opslag in, dan wijzigt de rol; mislukt de rol, dan gaat het oude geheim terug (`setup.mjs:40-50`).
  - De database `dzt_uren` wordt gemaakt met de eigenaar-rol als eigenaar als hij ontbreekt (`setup.mjs:52-54`).
  - `neemOver`: de database, alles wat `dzt_uren` bezit en het schema `public` gaan naar `dzt_uren_eigenaar`; `CREATE` op `public` wordt voor PUBLIC ingetrokken (`db.mjs:58-60`). Opnieuw draaien mag (`db.mjs:54`).
  - Migratie 007 geeft de app-rol lezen, toevoegen, wijzigen en wissen op alle tabellen in `public` en zet dezelfde rechten als standaard voor tabellen uit latere migraties (`migraties/007-rechten-runtime-rol.sql:7-12`).
  - Dezelfde migratie trekt in: wijzigen en wissen op `audit_event`; wissen op `offerte_versie`; toevoegen, wijzigen en wissen op `schema_migratie`, `rol_permissie` en `feature_flag` (`migraties/007-rechten-runtime-rol.sql:13-15`).
  - Het blok draait alleen als de rol `dzt_uren` bestaat en de migratie niet door die rol zelf wordt gedraaid (`migraties/007-rechten-runtime-rol.sql:6`). Latere migraties herhalen dat patroon (DAT-07).
  - Tabellen in een ander schema dan `public` vallen buiten de standaardrechten; hun migratie deelt de rechten zelf uit (bijvoorbeeld `migraties/941-financien.sql:79-84`).
  - De server migreert als eigenaar, sluit die verbinding en draait daarna als app-rol met een pool van 15 (`server.mjs:1701-1707`). Bij elke start voegt hij als eigenaar het account van de eigenaar van het portaal toe als het ontbreekt (`server.mjs:1705`; naam niet overgenomen).
  - De rechten per tabel na alle migraties: [rechten van de app-rol](../../regels-en-grenzen/rechten-van-de-app-rol.md).
- **Gegevens:** de rollen en rechten van PostgreSQL; de geheimenopslag (module geheimen-en-koppelingen).
- **Toets:** `toets.mjs:38-60` (zonder overname mislukt het migreren; `neemOver` twee keer; daarna is alles van de eigenaar); `toets.mjs:72-92` (FUND-08: de app-rol kan audit, rechten en vlaggen niet wijzigen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openDb`, `grens` | `db.mjs:16`, `db.mjs:31` |
| `neemOver` | `db.mjs:56` |
| de rollen maken | `setup.mjs:37` |
| standaardrechten en intrekkingen | `migraties/007-rechten-runtime-rol.sql:4` |
