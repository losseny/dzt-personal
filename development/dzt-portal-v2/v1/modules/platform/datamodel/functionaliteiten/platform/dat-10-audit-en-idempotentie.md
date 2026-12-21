# DAT-10 Audit, idempotentie en het logboek van migraties

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De audittrail van het portaal, de bon per opdracht (Idempotency-Key) en de tabel waarin staat welke migraties zijn toegepast.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/004-audit-en-idempotentie.sql`. `schema_migratie` wordt gemaakt door `migreer` (`db.mjs:95-96`). Later gewijzigd met ALTER TABLE in `migraties/1650-autovacuum-drukke-tabellen.sql:9` (per bestand de eerste regel).
- **Regels:**
  - `audit_event` is alleen toevoegen: een trigger weigert elke UPDATE en DELETE, ook voor de eigenaar-rol (`migraties/004-audit-en-idempotentie.sql:14-18`; `toets.mjs:92`).
  - De app-rol heeft daarnaast geen UPDATE en DELETE op `audit_event` (`migraties/007-rechten-runtime-rol.sql:13`; `toets.mjs:73-74`).
  - Een bon heeft een uuid als sleutel en een hash van 64 hexadecimale tekens van het verzoek (`migraties/004-audit-en-idempotentie.sql:21-27`).
  - `schema_migratie` wordt niet in een migratie gemaakt maar door `migreer` zelf (`db.mjs:95-96`). De app-rol kan er alleen in lezen (`migraties/007-rechten-runtime-rol.sql:15`).
  - `command_receipt` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:9`).
  - Migratie 008 schrijft zelf een regel in `audit_event` (`migraties/008-rollen-uit-harvest.sql:11-12`).
- **Gegevens:** 3 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), groei, inkoop, ketens, klantportaal, learning, oplevering, orders, salesapp, scripts, urenmcp, vandaag, webofferte, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/004-audit-en-idempotentie.sql` (helemaal); `migraties/007-rechten-runtime-rol.sql` (helemaal); `db.mjs` (helemaal). De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `audit_event` | `migraties/004-audit-en-idempotentie.sql:3` | `id`, `actor_id`, `actie`, `object_type`, `object_id`, `details`, `tijd` | lezen, toevoegen |
| `command_receipt` | `migraties/004-audit-en-idempotentie.sql:21` | `sleutel`, `actor_id`, `verzoek_hash`, `antwoord`, `tijd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `schema_migratie` | `db.mjs:95` | `nr`, `naam`, `hash`, `toegepast_op` | lezen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `audit_alleen_toevoegen` | `audit_event` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/004-audit-en-idempotentie.sql:18` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| migratie `004-audit-en-idempotentie.sql` | `migraties/004-audit-en-idempotentie.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
