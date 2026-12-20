# DAT-11 Vlaggen, instellingen en bedrijfsgegevens

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De schakelaars van het portaal (`feature_flag`), de tabel met één rij per instelling (`instelling`) en het bedrijfsoverzicht (`bedrijf_gegeven`).
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/006-koppelingen-en-flags.sql`, `migraties/011-facturen.sql`, `migraties/1250-bedrijfsgegevens.sql`. Later gewijzigd met ALTER TABLE in `migraties/1650-autovacuum-drukke-tabellen.sql:14` (per bestand de eerste regel).
- **Regels:**
  - Een vlag is een sleutel met `aan` en een toelichting; `aan` begint op `false` als de migratie niets anders zegt (`migraties/006-koppelingen-en-flags.sql:3-7`).
  - De app-rol kan `feature_flag` alleen lezen (`migraties/007-rechten-runtime-rol.sql:15`; `toets.mjs:76`). Een vlag verandert dus via een migratie of via een script dat als eigenaar-rol verbindt.
  - De sleutel van een instelling is één tot veertig kleine letters of onderstrepingstekens; de waarde is JSON (`migraties/011-facturen.sql:16-20`).
  - Migraties zetten zelf ook rijen in `instelling` (bijvoorbeeld `migraties/1016-vraag.sql:21`).
  - De app-rol kan `bedrijf_gegeven` alleen lezen (`migraties/1250-bedrijfsgegevens.sql:19-21`).
  - `instelling` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:14`).
- **Gegevens:** 3 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), acquisitie, amex, bedrijf, beveiliging, dag, declaraties, docmap, huisstijl, inkoop, inkooporder, kantoor, ketens, klanten, klantportaal, learning, mail, offboarding, payroll, scripts, teambord, urenmcp, verlof, vraagdzt, webofferte, werk, werknemers, wieiswaar.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/006-koppelingen-en-flags.sql` (helemaal); `migraties/011-facturen.sql:1-22`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `feature_flag` | `migraties/006-koppelingen-en-flags.sql:3` | `sleutel`, `aan`, `toelichting` | lezen |
| `instelling` | `migraties/011-facturen.sql:16` | `sleutel`, `waarde`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `bedrijf_gegeven` | `migraties/1250-bedrijfsgegevens.sql:5` | `id`, `rubriek`, `label`, `waarde`, `notitie`, `volgorde`, `bron_titel`, `bron_id`, `bron_datum` | lezen |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `006-koppelingen-en-flags.sql` | `migraties/006-koppelingen-en-flags.sql:1` |
| migratie `011-facturen.sql` | `migraties/011-facturen.sql:1` |
| migratie `1250-bedrijfsgegevens.sql` | `migraties/1250-bedrijfsgegevens.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
