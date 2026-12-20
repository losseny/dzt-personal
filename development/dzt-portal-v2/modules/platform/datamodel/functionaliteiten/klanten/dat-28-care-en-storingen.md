# DAT-28 Care-contracten, klantreis en storingen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De Care-contracten, de momenten van de klantreis, de rapporten, de mail van Care en de apparaten met hun meldingen.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/023-care-contracten.sql`, `migraties/1134-care-reis.sql`, `migraties/1135-storingen.sql`, `migraties/1221-care-rapport.sql`, `migraties/1310-care-maand-en-mail.sql`. Later gewijzigd met ALTER TABLE in `migraties/1140-triage-hardware.sql:7`, `migraties/1227-care-factuurklant.sql:4`, `migraties/1335-care-onboarding.sql:6` (per bestand de eerste regel).
- **Regels:**
  - De app-rol kan een moment van de klantreis niet wissen (`migraties/1134-care-reis.sql:45`) en een Care-rapport niet wissen (`migraties/1221-care-rapport.sql:46`).
  - De app-rol krijgt op `apparaat` en `apparaat_melding` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1135-storingen.sql:44`).
- **Gegevens:** 6 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), beveiliging, care, kantoor, klanten, klantportaal, orders, regels, scripts, vraagdzt, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `care_contract` | `migraties/023-care-contracten.sql:5` | `id`, `klant_id`, `project_id`, `omschrijving`, `periode`, `bedrag_cent`, `inbegrepen_min`, `van`, `tot`, `gemaakt_door`, `gemaakt_op`, `row_version` | alles (lezen, toevoegen, wijzigen, wissen) |
| `care_moment` | `migraties/1134-care-reis.sql:15` | `id`, `contract_id`, `sleutel`, `soort`, `gepland`, `stand`, `code`, `werkitem_id`, `draft_id`, `gemaakt`, `klaar_op`, `klaar_door` | lezen, toevoegen, wijzigen |
| `care_rapport` | `migraties/1221-care-rapport.sql:15` | `id`, `contract_id`, `kwartaal`, `stand`, `inhoud`, `bron`, `tekst`, `tekst_pogingen`, `gecontroleerd_door`, `gecontroleerd_op`, `goedgekeurd_op`, `document_id`, `draft_id`, `werkitem_id`, `gemaakt_door`, `gemaakt`, `gewijzigd`, `row_version` | lezen, toevoegen, wijzigen |
| `care_mail` | `migraties/1310-care-maand-en-mail.sql:21` | `id`, `contract_id`, `rapport_id`, `soort`, `stand`, `reden`, `door`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `apparaat` | `migraties/1135-storingen.sql:8` | `id`, `sleutel`, `locatie`, `naam`, `ip`, `klant_id`, `storing_sinds`, `laatste`, `ticket_id`, `gemaakt` | lezen, toevoegen, wijzigen |
| `apparaat_melding` | `migraties/1135-storingen.sql:23` | `id`, `apparaat_id`, `soort`, `op`, `bronnen`, `refs` | lezen, toevoegen, wijzigen |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `care_mail_welkom_een` | `care_mail` | `migraties/1310-care-maand-en-mail.sql:33` |
| `care_mail_rapport_een` | `care_mail` | `migraties/1310-care-maand-en-mail.sql:34` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `023-care-contracten.sql` | `migraties/023-care-contracten.sql:1` |
| migratie `1134-care-reis.sql` | `migraties/1134-care-reis.sql:1` |
| migratie `1135-storingen.sql` | `migraties/1135-storingen.sql:1` |
| migratie `1221-care-rapport.sql` | `migraties/1221-care-rapport.sql:1` |
| migratie `1310-care-maand-en-mail.sql` | `migraties/1310-care-maand-en-mail.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
