# DAT-40 Team: profiel, feedback, releases en AI-werknemers

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het profiel per collega, de keuze van het dashboard, de feedback van het team, de versies en release notes, het bord van de AI-sessies, de voortgang per project en de publicaties van de tweede agent.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1062-feedback.sql`, `migraties/1115-profiel.sql`, `migraties/1199-releases.sql`, `migraties/1293-werknemers.sql`, `migraties/1316-voortgang.sql`, `migraties/1326-dashboardkeuze.sql`, `migraties/1506-codex-publicatie.sql`. Later gewijzigd met ALTER TABLE in `migraties/1088-feedback-claude.sql:4`, `migraties/1132-feedback-vraag.sql:4`, `migraties/1162-feedback-besluit.sql:5`, `migraties/1223-checkin.sql:8`, `migraties/1295-werknemers-link.sql:3`, `migraties/1430-klantstand-en-zicht.sql:6` (per bestand de eerste regel).
- **Regels:**
  - `feedback` heeft beveiliging per rij: lezen en bijwerken mag de melder zelf of de eigenaar; toevoegen alleen de melder zelf (`migraties/1062-feedback.sql:36-40`).
  - `dashboard_keuze` heeft beveiliging per rij: lezen mag de persoon zelf of de eigenaar; toevoegen, bijwerken en wissen alleen de persoon zelf (`migraties/1326-dashboardkeuze.sql:13-17`).
  - Beide gebruiken de functies `learning.ik()` en `learning.eigenaar()` uit het schema `learning` (`migraties/961-learning.sql:24-25`).
  - De app-rol kan `werknemer_werkplek` alleen lezen (`migraties/1293-werknemers.sql:55`).
  - De app-rol krijgt op `release` en `release_gezien` eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1199-releases.sql:34`).
- **Gegevens:** 11 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: codex, hr, kantoor, profiel, releases, scripts, seizoen, urenapp, voortgang, werknemers.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1326-dashboardkeuze.sql:13-17` (de regels van de telling); `migraties/961-learning.sql:1-42`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `profiel` | `migraties/1115-profiel.sql:4` | `gebruiker_id`, `functie`, `telefoon`, `over_mij`, `specialismen`, `foto`, `foto_type`, `foto_op`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `dashboard_keuze` | `migraties/1326-dashboardkeuze.sql:5` | `gebruiker_id`, `rol`, `borden`, `opmerking`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `feedback` | `migraties/1062-feedback.sql:6` | `id`, `uuid`, `gebruiker_id`, `soort`, `verwacht`, `gebeurd`, `scherm`, `beeld`, `beeld_type`, `week`, `cijfer`, `goed`, `minder`, `gesprek`, `ai_soort`, `ai_samenvatting`, `ai_actie`, `ai_code`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `release` | `migraties/1199-releases.sql:9` | `id`, `versie`, `op`, `titel`, `punten`, `voor`, `feedback` | lezen |
| `release_gezien` | `migraties/1199-releases.sql:19` | `gebruiker_id`, `release_id`, `op` | lezen, toevoegen, wijzigen |
| `werknemer_werkplek` | `migraties/1293-werknemers.sql:6` | `id`, `label`, `hash`, `actief` | lezen |
| `ai_sessie` | `migraties/1293-werknemers.sql:13` | `sessie_id`, `werkplek_id`, `titel`, `computer`, `map`, `branch`, `stand`, `taken`, `afsluiting`, `compacties`, `begonnen`, `laatst`, `wacht_sinds`, `gemeld` | alles (lezen, toevoegen, wijzigen, wissen) |
| `ai_gebeurtenis` | `migraties/1293-werknemers.sql:31` | `id`, `sessie_id`, `soort`, `tijd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `voortgang_rij` | `migraties/1316-voortgang.sql:5` | `id`, `project_id`, `sleutel`, `groep`, `naam`, `stand`, `diagnose`, `actie`, `onderdelen`, `notitie`, `in_bron`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `voortgang_bron` | `migraties/1316-voortgang.sql:20` | `project_id`, `drive_id`, `blad`, `ontvanger_email`, `ontvanger_naam`, `taal`, `dagstatus`, `gelezen_op`, `fout`, `laatste_status`, `gezet_door`, `gezet_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `codex_publicatie` | `migraties/1506-codex-publicatie.sql:6` | `id`, `branch`, `sha`, `basis`, `bestanden`, `titel`, `stand`, `review_op`, `goedgekeurd_op`, `gepubliceerd_op`, `teruggedraaid_op`, `merge_sha`, `reden`, `aangemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |

## Beveiliging per rij

| Tabel | Soort | Vindplaats | Regels (naam en handeling) |
|---|---|---|---|
| `dashboard_keuze` | ENABLE | `migraties/1326-dashboardkeuze.sql:13` | `lezen` (SELECT, `migraties/1326-dashboardkeuze.sql:14`); `zelf` (INSERT, `migraties/1326-dashboardkeuze.sql:15`); `bijwerken` (UPDATE, `migraties/1326-dashboardkeuze.sql:16`); `weg` (DELETE, `migraties/1326-dashboardkeuze.sql:17`) |
| `feedback` | ENABLE | `migraties/1062-feedback.sql:36` | `lezen` (SELECT, `migraties/1062-feedback.sql:37`); `zelf` (INSERT, `migraties/1062-feedback.sql:38`); `bijwerken` (UPDATE, `migraties/1062-feedback.sql:40`) |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `feedback_week` | `feedback` | `migraties/1062-feedback.sql:34` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1062-feedback.sql` | `migraties/1062-feedback.sql:1` |
| migratie `1115-profiel.sql` | `migraties/1115-profiel.sql:1` |
| migratie `1199-releases.sql` | `migraties/1199-releases.sql:1` |
| migratie `1293-werknemers.sql` | `migraties/1293-werknemers.sql:1` |
| migratie `1316-voortgang.sql` | `migraties/1316-voortgang.sql:1` |
| migratie `1326-dashboardkeuze.sql` | `migraties/1326-dashboardkeuze.sql:1` |
| migratie `1506-codex-publicatie.sql` | `migraties/1506-codex-publicatie.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
