# DAT-09 Identiteit, rollen en rechten

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De tabellen die bepalen wie iemand is en wat hij mag: rechten per rol, modules die per persoon uit staan, sessies van de eigen login, mislukte inlogpogingen, het tweede slot van de eigenaar en de limieten van de team-MCP per persoon.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/003-identiteit-en-rechten.sql`, `migraties/018-toegang-per-persoon.sql`, `migraties/401-google-login.sql`, `migraties/1190-mcp-limieten.sql`, `migraties/1530-eigenaar-slot.sql`, `migraties/1611-inlog-fouten.sql`. Later gewijzigd met ALTER TABLE in `migraties/961-learning.sql:20`, `migraties/1014-rollen-team.sql:7`, `migraties/1213-klant-login.sql:23` (per bestand de eerste regel).
- **Regels:**
  - Een recht is een rij `(rol, permissie)`; ontbreekt de rij, dan is het nee (`migraties/003-identiteit-en-rechten.sql:7-13`). De eerste rijen staan in `migraties/003-identiteit-en-rechten.sql:14-22`.
  - De app-rol `dzt_uren` kan `rol_permissie` alleen lezen (`migraties/007-rechten-runtime-rol.sql:15`; `toets.mjs:75`). Rechten veranderen dus via een migratie of via de eigenaar-rol.
  - De lijst van rollen in de CHECK van `rol_permissie` is na `migraties/1014-rollen-team.sql:7-8`: `admin`, `manager`, `medewerker`, `finance`, `stagiair`, `techlead`. De rollen `agent`, `partner`, `marketing`, `klant` en `kantoorscherm` staan wel in de CHECK van `gebruiker` (`migraties/1196-kantoorscherm.sql:6`) en niet in die van `rol_permissie`.
  - Per persoon kan een module uit; de naam van de module is twee tot twintig kleine letters (`migraties/018-toegang-per-persoon.sql:4-10`). Dezelfde migratie geeft elke rol die al een recht had het recht `mail.gebruiken` (`migraties/018-toegang-per-persoon.sql:12`).
  - De rechten van de rol `techlead` staan in één migratie die alleen toevoegt (`migraties/1560-techlead-rechten.sql:7-31`).
  - `eigenaar_slot` heeft precies één rij (`migraties/1530-eigenaar-slot.sql:9`, `migraties/1530-eigenaar-slot.sql:19`) met een stand `uit`, `schaduw` of `aan` die op `schaduw` begint (`migraties/1530-eigenaar-slot.sql:10`).
  - De app-rol mag in `eigenaar_slot` alleen een vaste lijst kolommen bijwerken; de kolom `stand` hoort daar niet bij (`migraties/1530-eigenaar-slot.sql:45-47`).
  - Van een herstelcode en van een ontgrendeling staat alleen een hash van 32 bytes in de tabel (`migraties/1530-eigenaar-slot.sql:32`, `migraties/1530-eigenaar-slot.sql:37`).
  - `mcp_limiet` heeft per persoon hooguit één rij; de app-rol mag er niet in wissen (`migraties/1190-mcp-limieten.sql:5-23`).
  - De tabel `sessie` kreeg twee indexen op de verlooptijden (`migraties/1352-verbeterpunten-migraties-3.sql:6-7`).
- **Gegevens:** 9 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), beveiliging, eigenaarslot, klantportaal, scripts, urenmcp, verslag, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/003-identiteit-en-rechten.sql` (helemaal); `migraties/018-toegang-per-persoon.sql` (helemaal); `migraties/1530-eigenaar-slot.sql:1-49`; `migraties/1560-techlead-rechten.sql:1-31`; `migraties/1190-mcp-limieten.sql:1-23`; `migraties/1014-rollen-team.sql:1-8`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `rol_permissie` | `migraties/003-identiteit-en-rechten.sql:7` | `rol`, `permissie` | lezen |
| `gebruiker_uit` | `migraties/018-toegang-per-persoon.sql:4` | `gebruiker_id`, `module`, `gezet_door`, `gezet_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `sessie` | `migraties/401-google-login.sql:8` | `hash`, `gebruiker_id`, `aangemaakt`, `laatst_gezien`, `verloopt`, `max_tot`, `ip`, `apparaat` | alles (lezen, toevoegen, wijzigen, wissen) |
| `inlog_fout` | `migraties/1611-inlog-fouten.sql:8` | `soort`, `sleutel`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `eigenaar_slot` | `migraties/1530-eigenaar-slot.sql:8` | `id`, `stand`, `totp_geheim`, `totp_nieuw`, `totp_stap`, `webauthn_id`, `mislukt`, `slot_tot`, `gewijzigd` | lezen, wijzigen van een lijst kolommen |
| `eigenaar_passkey` | `migraties/1530-eigenaar-slot.sql:21` | `id`, `alg`, `jwk`, `teller`, `naam`, `gemaakt`, `laatst` | alles (lezen, toevoegen, wijzigen, wissen) |
| `eigenaar_herstelcode` | `migraties/1530-eigenaar-slot.sql:31` | `hash`, `gebruikt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `eigenaar_ontgrendeling` | `migraties/1530-eigenaar-slot.sql:36` | `hash`, `adres`, `verloopt`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `mcp_limiet` | `migraties/1190-mcp-limieten.sql:5` | `gebruiker_id`, `totaal`, `taak_aanmaken`, `taak_bijwerken`, `ticket_maken`, `offerte_opstellen`, `per_aanroep`, `door`, `gewijzigd`, `row_version` | lezen, toevoegen, wijzigen |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `003-identiteit-en-rechten.sql` | `migraties/003-identiteit-en-rechten.sql:1` |
| migratie `018-toegang-per-persoon.sql` | `migraties/018-toegang-per-persoon.sql:1` |
| migratie `401-google-login.sql` | `migraties/401-google-login.sql:1` |
| migratie `1190-mcp-limieten.sql` | `migraties/1190-mcp-limieten.sql:1` |
| migratie `1530-eigenaar-slot.sql` | `migraties/1530-eigenaar-slot.sql:1` |
| migratie `1611-inlog-fouten.sql` | `migraties/1611-inlog-fouten.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
