# DAT-15 Uren

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De urenregels, de weekstatus, de timer, de tarieven en de hulptabellen van de agenda-automaat, de assistent, de herinnering en de koppeling van een uur aan een taak of ticket. De module Uren beschrijft het gebruik.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/001-basis.sql`, `migraties/009-uren-week.sql`, `migraties/010-agenda-per-persoon.sql`, `migraties/029-uren-assistent.sql`, `migraties/996-urenapp.sql`, `migraties/998-uren-herinnering.sql`, `migraties/1020-werk.sql`, `migraties/1185-reisrij.sql`, `migraties/1520-uren-per-taak.sql`. Later gewijzigd met ALTER TABLE in `migraties/002-geld-en-minuten.sql:5`, `migraties/004-audit-en-idempotentie.sql:29`, `migraties/1111-uren-mcp.sql:4`, `migraties/1153-uur-bron-agenda.sql:5` (per bestand de eerste regel).
- **Regels:**
  - Een vergrendeld uur kan niet worden gewijzigd of gewist: de trigger `uur_slot` weigert (`migraties/001-basis.sql:78-86`). De uitzondering is de instelling `app.import = aan` en die geldt alleen als niet de app-rol de wijziging doet (`migraties/007-rechten-runtime-rol.sql:21-27`; `toets.mjs:88`).
  - De import uit Harvest zet die instelling per transactie (`harvest.mjs:69`); migraties 002 en 009 zetten hem voor hun eigen omzetting (`migraties/002-geld-en-minuten.sql:3`, `migraties/009-uren-week.sql:24`).
  - De duur staat in hele minuten van 1 tot en met 1440; de kolom `uren` is in migratie 002 omgerekend en verwijderd (`migraties/002-geld-en-minuten.sql:5-9`).
  - `uur` heeft een `row_version` groter dan nul (`migraties/004-audit-en-idempotentie.sql:29`).
  - `tarief` is alleen toevoegen: een trigger weigert UPDATE en DELETE en de app-rol heeft die rechten niet (`migraties/009-uren-week.sql:63`, `migraties/009-uren-week.sql:76`; `toets.mjs:554`).
  - Een tarief is een kosttarief per medewerker of een verkooptarief per project (`migraties/009-uren-week.sql:60-61`).
  - Bij goedkeuren krijgt een uur een kopie van het kost- en verkooptarief in eigen kolommen (`migraties/009-uren-week.sql:65-66`).
  - Een verandering van de status van een week roept de functie `uur_week_inbox` aan (`migraties/1105-inbox-breed.sql:17-24`; opnieuw gedefinieerd in `migraties/1201-uren-opmerking.sql:5`).
  - De app-rol mag in `projectstap_uur` precies wat `migraties/1520-uren-per-taak.sql:25` en de regels daarna geven; zie de tabel hieronder.
  - `app_feedback` heeft in de inventaris geen gebruik in de code (`migraties/996-urenapp.sql:8`; [inventaris/tabellen](../../../../../inventaris/tabellen/tabellen.md)).
- **Gegevens:** 11 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), amex, care, declaraties, hr, kantoor, klanten, mail, payroll, scripts, team, teambord, urenapp, urenmcp, vandaag, verlof, werk, wieiswaar.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/001-basis.sql` (helemaal); `migraties/002-geld-en-minuten.sql` (helemaal); `migraties/007-rechten-runtime-rol.sql` (helemaal); `migraties/009-uren-week.sql:60-78`; de beschrijving van de module Uren ([gegevens](../../../../uren-en-reizen/uren/gegevens.md)). De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `uur` | `migraties/001-basis.sql:57` | `id`, `gebruiker_id`, `project_id`, `taak_id`, `datum`, `uren`, `notitie`, `factureerbaar`, `vergrendeld`, `factuur`, `harvest_id`, `harvest`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `uur_week` | `migraties/009-uren-week.sql:7` | `gebruiker_id`, `week`, `status`, `regels`, `totaal_min`, `ingediend_door`, `ingediend_op`, `beoordeeld_door`, `beoordeeld_op`, `reden` | alles (lezen, toevoegen, wijzigen, wissen) |
| `timer` | `migraties/009-uren-week.sql:39` | `gebruiker_id`, `project_id`, `taak_id`, `notitie`, `kwalificatie`, `gestart` | alles (lezen, toevoegen, wijzigen, wissen) |
| `tarief` | `migraties/009-uren-week.sql:50` | `id`, `soort`, `gebruiker_id`, `project_id`, `taak_id`, `cent_per_uur`, `geldig_vanaf`, `gemaakt_door`, `gemaakt_op` | lezen, toevoegen |
| `agenda_auto_run` | `migraties/010-agenda-per-persoon.sql:6` | `gebruiker_id`, `datum`, `geschreven`, `overgeslagen`, `reden`, `tijd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `uur_assistent` | `migraties/029-uren-assistent.sql:7` | `gebruiker_id`, `sleutel`, `datum`, `antwoord`, `uur_id`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `uren_herinnering_dag` | `migraties/998-uren-herinnering.sql:8` | `gebruiker_id`, `dag`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `plek` | `migraties/1185-reisrij.sql:16` | `id`, `naam`, `adres`, `gemaakt_door`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `app_feedback` | `migraties/996-urenapp.sql:8` | `id`, `gebruiker_id`, `module`, `tekst`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectstap_uur` | `migraties/1520-uren-per-taak.sql:6` | `uur_id`, `projectstap_id`, `gebruiker_id`, `gemaakt` | lezen, toevoegen, wissen |
| `werk_uur` | `migraties/1020-werk.sql:91` | `uur_id`, `werkitem_id`, `gebruiker_id`, `gemaakt` | lezen, toevoegen, wissen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `uur_slot` | `uur` | BEFORE UPDATE OR DELETE | `uur_slot` | `migraties/001-basis.sql:86` |
| `uur_week_inbox` | `uur_week` | AFTER UPDATE OF status | `uur_week_inbox` | `migraties/1105-inbox-breed.sql:24` |
| `tarief_alleen_toevoegen` | `tarief` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/009-uren-week.sql:63` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `plek_naam` | `plek` | `migraties/1185-reisrij.sql:23` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| functie `uur_slot` (elke definitie; de laatste geldt) | `migraties/001-basis.sql:78`, `migraties/007-rechten-runtime-rol.sql:21` |
| functie `uur_week_inbox` (elke definitie; de laatste geldt) | `migraties/1105-inbox-breed.sql:17`, `migraties/1201-uren-opmerking.sql:5` |
| migratie `001-basis.sql` | `migraties/001-basis.sql:1` |
| migratie `009-uren-week.sql` | `migraties/009-uren-week.sql:1` |
| migratie `010-agenda-per-persoon.sql` | `migraties/010-agenda-per-persoon.sql:1` |
| migratie `029-uren-assistent.sql` | `migraties/029-uren-assistent.sql:1` |
| migratie `996-urenapp.sql` | `migraties/996-urenapp.sql:1` |
| migratie `998-uren-herinnering.sql` | `migraties/998-uren-herinnering.sql:1` |
| migratie `1020-werk.sql` | `migraties/1020-werk.sql:1` |
| migratie `1185-reisrij.sql` | `migraties/1185-reisrij.sql:1` |
| migratie `1520-uren-per-taak.sql` | `migraties/1520-uren-per-taak.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
