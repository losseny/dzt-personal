# DAT-16 Ritten, reizen en declaraties

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De ritten met hun tarief, export en doorbelasting, het vertrekadres per medewerker, de declaraties met hun bundel en de tabellen van de reiskosten bij een buitenlandreis.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/016-ritten.sql`, `migraties/017-ritten-export-factuur-amex.sql`, `migraties/019-declaraties.sql`, `migraties/024-vertrekadres.sql`, `migraties/1270-reiskosten-buitenland.sql`, `migraties/1276-reis-plek-project.sql`, `migraties/1321-declaratie-akkoord.sql`, `migraties/1325-reiskosten-tab.sql`. Later gewijzigd met ALTER TABLE in `migraties/028-rit-parkeerbon.sql:4`, `migraties/601-rit-betaalwijzen.sql:5`, `migraties/1154-rit-vliegtuig.sql:3`, `migraties/1185-reisrij.sql:7`, `migraties/1187-rit-doel.sql:5` (per bestand de eerste regel).
- **Regels:**
  - `rit_tarief` en `rit_doorbelasting` zijn alleen toevoegen: een trigger weigert UPDATE en DELETE (`migraties/016-ritten.sql:38`, `migraties/017-ritten-export-factuur-amex.sql:29`).
  - De app-rol krijgt op `declaratie_bundel`, `reis` en `reis_boeking` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1321-declaratie-akkoord.sql:35`, `migraties/1270-reiskosten-buitenland.sql:63`).
- **Gegevens:** 11 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), amex, dag, declaraties, mail, payroll, scripts, urenapp, urenmcp.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `rit` | `migraties/016-ritten.sql:4` | `id`, `gebruiker_id`, `datum`, `agenda_id`, `agenda_titel`, `bestemming`, `project_id`, `vervoer`, `betaald`, `km_hm`, `kosten_cent`, `notitie`, `row_version`, `gemaakt_op`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `rit_tarief` | `migraties/016-ritten.sql:30` | `id`, `vervoer`, `cent_per_km`, `geldig_vanaf`, `gemaakt_door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `rit_export` | `migraties/017-ritten-export-factuur-amex.sql:6` | `id`, `tot`, `aantal`, `totaal_cent`, `gemaakt_door`, `gemaakt_op`, `verwerkt_door`, `verwerkt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `rit_doorbelasting` | `migraties/017-ritten-export-factuur-amex.sql:22` | `id`, `cent_per_km`, `geldig_vanaf`, `gemaakt_door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `gebruiker_vertrekadres` | `migraties/024-vertrekadres.sql:5` | `gebruiker_id`, `adres`, `row_version`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `declaratie` | `migraties/019-declaraties.sql:4` | `id`, `gebruiker_id`, `datum`, `soort`, `omschrijving`, `bedrag_cent`, `btw_cent`, `betaald`, `project_id`, `notitie`, `bon`, `bon_type`, `bon_sha256`, `export_id`, `vergoeding_cent`, `amex_id`, `row_version`, `gemaakt_op`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `declaratie_bundel` | `migraties/1321-declaratie-akkoord.sql:12` | `id`, `maand`, `ontvanger`, `deel`, `delen`, `ids`, `stand`, `reden`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `reis` | `migraties/1270-reiskosten-buitenland.sql:15` | `id`, `gebruiker_id`, `van`, `tot`, `plaatsen`, `afgehandeld_op`, `code`, `todo_id`, `blok`, `gemaakt_op` | lezen, toevoegen, wijzigen |
| `reis_boeking` | `migraties/1270-reiskosten-buitenland.sql:31` | `bron`, `gebruiker_id`, `actor`, `thread_id`, `gmail_thread`, `soort`, `van`, `tot`, `plaats`, `naam`, `nummer`, `bedrag_cent`, `valuta`, `amex`, `passagiers`, `geannuleerd`, `reis_id`, `gemaakt_op` | lezen, toevoegen, wijzigen |
| `reis_plek` | `migraties/1276-reis-plek-project.sql:8` | `gebruiker_id`, `plaats`, `project_id`, `gezet_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `reis_gepland` | `migraties/1325-reiskosten-tab.sql:11` | `id`, `project_id`, `van`, `tot`, `wie`, `plaats`, `schatting_cent`, `notitie`, `door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `rit_tarief_alleen_toevoegen` | `rit_tarief` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/016-ritten.sql:38` |
| `rit_doorbelasting_alleen_toevoegen` | `rit_doorbelasting` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/017-ritten-export-factuur-amex.sql:29` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `rit_agenda_eenmaal` | `rit` | `migraties/016-ritten.sql:24` |
| `rit_dag_eenmaal` | `rit` | `migraties/016-ritten.sql:25` |
| `rit_amex_eenmaal` | `rit` | `migraties/017-ritten-export-factuur-amex.sql:60` |
| `declaratie_amex_eenmaal` | `declaratie` | `migraties/019-declaraties.sql:27` |
| `declaratie_bron_eenmaal` | `declaratie` | `migraties/1270-reiskosten-buitenland.sql:13` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| migratie `016-ritten.sql` | `migraties/016-ritten.sql:1` |
| migratie `017-ritten-export-factuur-amex.sql` | `migraties/017-ritten-export-factuur-amex.sql:1` |
| migratie `019-declaraties.sql` | `migraties/019-declaraties.sql:1` |
| migratie `024-vertrekadres.sql` | `migraties/024-vertrekadres.sql:1` |
| migratie `1270-reiskosten-buitenland.sql` | `migraties/1270-reiskosten-buitenland.sql:1` |
| migratie `1276-reis-plek-project.sql` | `migraties/1276-reis-plek-project.sql:1` |
| migratie `1321-declaratie-akkoord.sql` | `migraties/1321-declaratie-akkoord.sql:1` |
| migratie `1325-reiskosten-tab.sql` | `migraties/1325-reiskosten-tab.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
