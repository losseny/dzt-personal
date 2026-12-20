# DAT-41 Notities, kennisbank en verslagen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De notities met hun versies, vragen, todo's en mail, de stemnotities, de meetings uit de dicteer-app en de kennisbank met vragen, plaatjes, versies en bijlagen.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/020-notities.sql`, `migraties/1004-notitie-dynamisch.sql`, `migraties/1006-notitie-verwerken.sql`, `migraties/1008-kennisbank.sql`, `migraties/1009-kennisbank-vraag.sql`, `migraties/1011-kennis-beeld.sql`, `migraties/1040-stemnotitie.sql`, `migraties/1050-wispr.sql`, `migraties/1209-kennis-in-postgres.sql`, `migraties/1415-kennis-bijlagen.sql`. Later gewijzigd met ALTER TABLE in `migraties/1005-notitie-voorbereiding.sql:3`, `migraties/1007-klantdossier.sql:37`, `migraties/1044-concept-voorstel.sql:10`, `migraties/1056-verslag.sql:5`, `migraties/1150-meeting-per-dag.sql:3`, `migraties/1344-vraagdzt.sql:30` (per bestand de eerste regel).
- **Regels:**
  - `notitie_versie` is alleen toevoegen: een trigger weigert UPDATE en DELETE (`migraties/020-notities.sql:40`).
  - De app-rol kan in `stem_toestel` niet toevoegen en niet wissen (`migraties/1040-stemnotitie.sql:39`).
- **Gegevens:** 13 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), dag, kantoor, klanten, klus, learning, mail, scripts, stemnotitie, vandaag, verslag, vraagdzt, werk, wispr, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `notitie` | `migraties/020-notities.sql:5` | `id`, `uuid`, `project_id`, `titel`, `tekst`, `prive`, `gemaakt_door`, `gewijzigd_door`, `gemaakt_op`, `gewijzigd_op`, `verwijderd_op`, `row_version`, `notion_page_id`, `notion_blok_id`, `notion_parent`, `notion_rv`, `notion_fout`, `notion_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `notitie_versie` | `migraties/020-notities.sql:30` | `id`, `notitie_id`, `row_version`, `titel`, `tekst`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `notitie_vraag` | `migraties/1004-notitie-dynamisch.sql:17` | `id`, `notitie_id`, `vraag`, `bron`, `antwoord`, `antwoord_door`, `antwoord_op`, `gemaakt_op`, `weg_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `notitie_todo` | `migraties/1004-notitie-dynamisch.sql:32` | `id`, `notitie_id`, `sleutel`, `titel`, `deadline`, `uitleg`, `volgende_stap`, `stand`, `notion_id`, `fout`, `gemaakt_op`, `besloten_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `notitie_mail` | `migraties/1006-notitie-verwerken.sql:8` | `id`, `notitie_id`, `sleutel`, `aan_naam`, `aan`, `onderwerp`, `tekst`, `stand`, `draft_id`, `fout`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `stem_toestel` | `migraties/1040-stemnotitie.sql:6` | `id`, `gebruiker_id`, `label`, `hash`, `actief`, `laatst_gezien` | lezen, wijzigen |
| `stem_notitie` | `migraties/1040-stemnotitie.sql:16` | `id`, `toestel_id`, `ontvangen_op`, `ingesproken_op`, `ruw`, `geheimen`, `status`, `notitie_id`, `voorstel_klant_id`, `score`, `schade`, `model`, `prompt_versie`, `pogingen`, `wacht_tot`, `fout`, `verwerkt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `wispr_meeting` | `migraties/1050-wispr.sql:4` | `meeting_id`, `notitie_id`, `stand`, `gelezen_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kennis_item` | `migraties/1008-kennisbank.sql:6` | `notion_id`, `titel`, `component`, `soort`, `status`, `symptoom`, `oplossing`, `versie`, `kb_link`, `inhoud`, `bewerkt`, `gelezen_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kennis_vraag` | `migraties/1009-kennisbank-vraag.sql:4` | `id`, `gebruiker_id`, `vraag`, `antwoord`, `code`, `item_ids`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kennis_beeld` | `migraties/1011-kennis-beeld.sql:6` | `blok_id`, `notion_id`, `mime`, `bytes`, `gelezen_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kennis_versie` | `migraties/1209-kennis-in-postgres.sql:10` | `id`, `item_id`, `titel`, `component`, `soort`, `status`, `symptoom`, `oplossing`, `versie`, `kb_link`, `inhoud`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `kennis_bijlage` | `migraties/1415-kennis-bijlagen.sql:6` | `id`, `item_id`, `naam`, `soort`, `bytes`, `sha256`, `versie`, `vervangt`, `door`, `op`, `vervallen` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `notitie_versie_alleen_toevoegen` | `notitie_versie` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/020-notities.sql:40` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `notitie_meeting_dag` | `notitie` | `migraties/1150-meeting-per-dag.sql:4` |
| `stem_notitie_notitie` | `stem_notitie` | `migraties/1040-stemnotitie.sql:36` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| migratie `020-notities.sql` | `migraties/020-notities.sql:1` |
| migratie `1004-notitie-dynamisch.sql` | `migraties/1004-notitie-dynamisch.sql:1` |
| migratie `1006-notitie-verwerken.sql` | `migraties/1006-notitie-verwerken.sql:1` |
| migratie `1008-kennisbank.sql` | `migraties/1008-kennisbank.sql:1` |
| migratie `1009-kennisbank-vraag.sql` | `migraties/1009-kennisbank-vraag.sql:1` |
| migratie `1011-kennis-beeld.sql` | `migraties/1011-kennis-beeld.sql:1` |
| migratie `1040-stemnotitie.sql` | `migraties/1040-stemnotitie.sql:1` |
| migratie `1050-wispr.sql` | `migraties/1050-wispr.sql:1` |
| migratie `1209-kennis-in-postgres.sql` | `migraties/1209-kennis-in-postgres.sql:1` |
| migratie `1415-kennis-bijlagen.sql` | `migraties/1415-kennis-bijlagen.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
