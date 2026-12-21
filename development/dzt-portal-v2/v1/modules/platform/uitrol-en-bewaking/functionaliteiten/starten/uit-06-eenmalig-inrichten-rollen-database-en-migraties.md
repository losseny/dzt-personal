# UIT-06 Eenmalig inrichten: rollen, database en migraties

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `setup.mjs` maakt twee databaserollen en de database `dzt_uren`, bewaart de wachtwoorden van de rollen in de geheimenstore en draait de migraties.
- **Stand in v1:** aan; opnieuw draaien mag volgens het commentaar (`setup.mjs:6`).
- **Wie:** wie het wachtwoord van de PostgreSQL-superuser kent en in de productiemap staat (`setup.mjs:17`, `setup.mjs:32`).
- **Schermen:** geen scherm; `npm run setup` (`package.json:7`); ook de eerste stap van `npm run bijwerken` (`package.json:8`, UIT-09).
- **Routes, functie of taak:** geen route; het script `setup.mjs`.
- **Regels:**
  - Het slot in de strenge vorm (`setup.mjs:16-17`).
  - Het wachtwoord van de superuser komt via de terminal binnen en wordt niet getoond (`setup.mjs:19-26`, `setup.mjs:32`). Een fout wachtwoord (code `28P01`) stopt zonder iets te wijzigen (`setup.mjs:34-36`).
  - De rollen zijn `dzt_uren_eigenaar` en `dzt_uren`, beide `LOGIN NOSUPERUSER NOBYPASSRLS`; bestaat de rol al, dan krijgt hij een nieuw wachtwoord (`setup.mjs:37-46`).
  - Volgorde: eerst het nieuwe wachtwoord in de geheimenstore, dan de rol; mislukt de rol, dan gaat het oude geheim terug (`setup.mjs:40-50`). De plekken in de store heten `postgres-eigenaar` en `postgres` (`setup.mjs:37`).
  - De database `dzt_uren` wordt gemaakt met `dzt_uren_eigenaar` als eigenaar als hij nog niet bestaat (`setup.mjs:52-54`).
  - Daarna `neemOver` als superuser en `migreer` als eigenaar-rol (`setup.mjs:56-64`); beide functies staan in `db.mjs` (module datamodel).
- **Gegevens:** leest `pg_roles` en `pg_database`; schrijft via `migreer` alles wat de migraties maken.
- **Toets:** `productieslot-toets.mjs:33` (het slot staat voor de verbinding). De rest: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; `neemOver` en `migreer` zijn niet gelezen buiten `db.mjs:56-61` en `db.mjs:85-91`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraag` (invoer zonder echo) | `setup.mjs:19` |
| Rollen en geheimen | `setup.mjs:37-51` |
| Database, `neemOver`, `migreer` | `setup.mjs:52-65`, `db.mjs:56`, `db.mjs:91` |
