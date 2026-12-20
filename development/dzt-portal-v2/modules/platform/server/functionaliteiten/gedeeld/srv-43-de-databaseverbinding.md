# SRV-43 De databaseverbinding en de pool

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `openDb` maakt een pool van verbindingen met PostgreSQL, in één van twee rollen: `runtime` voor de app en `eigenaar` voor migraties en imports.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker; aangeroepen door `server.mjs`, de scripts en de toetsen.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `openDb({ rol, max })` (`db.mjs:16-27`), `grens` (`db.mjs:31`), `metFoutvanger` (`db.mjs:35-38`).
- **Regels:**
  - Productie: host `127.0.0.1`, poort 5432, database `dzt_uren`; de gebruiker is `dzt_uren` (runtime) of `dzt_uren_eigenaar` (eigenaar) (`db.mjs:20`, `db.mjs:26`).
  - Het wachtwoord komt uit de geheimenstore onder de naam `postgres` of `postgres-eigenaar`; ontbreekt het, dan een fout die naar `npm run setup` wijst (`db.mjs:20-22`).
  - Toetsen: met `UREN_PG` (runtime) of `UREN_PG_EIGENAAR` (eigenaar) als verbindingsstring wordt de store niet gelezen en is de pool altijd 5, wat de aanroeper ook vraagt (`db.mjs:17-19`).
  - Standaard `max` is 5; `server.mjs` vraagt 15 (`db.mjs:16`, `server.mjs:1707`).
  - Verbindingen blijven open (`idleTimeoutMillis: 0`); een verbinding uit de pool krijgen wacht hooguit 10.000 ms (`db.mjs:23-26`).
  - Een statement van de runtime-rol mag hooguit 120.000 ms duren; voor de eigenaar geldt geen grens (`db.mjs:29-31`).
  - Een fout op de pool wordt gelogd als `db_verbinding_weg` met de code, zodat het proces niet stopt (`db.mjs:33-37`).
  - Het type `date` komt terug als tekst `JJJJ-MM-DD`; `numeric` blijft tekst (`db.mjs:9-10`).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `toets.mjs:22` importeert `openDb`; `toets.mjs:72` toetst wat de runtime-rol niet mag.
- **Zekerheid:** `[gecontroleerd]`. `geheimen.mjs` en `toetsdb.mjs` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openDb` | `db.mjs:16` |
| `grens`, `metFoutvanger` | `db.mjs:31`, `db.mjs:35` |
| Typeparser voor `date` | `db.mjs:10` |
