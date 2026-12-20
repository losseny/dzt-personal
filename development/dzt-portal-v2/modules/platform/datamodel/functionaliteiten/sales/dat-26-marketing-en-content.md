# DAT-26 Marketing en content

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De tabellen van de module Marketing (leden, pijlers, posts, beelden) en van de Content Hub.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1141-content.sql`, `migraties/1160-marketing.sql`. Later gewijzigd met ALTER TABLE in `migraties/1142-content-vertaling.sql:3`, `migraties/1163-marketing-notities.sql:4` (per bestand de eerste regel).
- **Regels:**
  - De app-rol krijgt op alle vijf de tabellen eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1160-marketing.sql:81`, `migraties/1141-content.sql:31`).
  - Migratie 1160 voegt de rol `marketing` toe aan de lijst van rollen van `gebruiker` (`migraties/1160-marketing.sql:8-9`).
- **Gegevens:** 5 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: content, marketing, scripts.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `marketing_lid` | `migraties/1160-marketing.sql:12` | `gebruiker_id`, `door`, `sinds` | lezen, toevoegen, wissen |
| `marketing_pilaar` | `migraties/1160-marketing.sql:18` | `id`, `naam`, `actief`, `notion_id` | lezen, toevoegen, wijzigen |
| `marketing_post` | `migraties/1160-marketing.sql:25` | `id`, `titel`, `hook`, `tekst`, `eerste_comment`, `pilaar_id`, `segmenten`, `taal`, `visual`, `auteur_id`, `status`, `gepland_op`, `opmerking`, `post_url`, `gepubliceerd_op`, `impressions`, `reach`, `reactions`, `comments`, `shares`, `saves`, `clicks`, `profielbezoeken`, `volgers`, `notion_id`, `gemaakt_door`, `gemaakt`, `gewijzigd`, `row_version` | alles (lezen, toevoegen, wijzigen, wissen) |
| `marketing_beeld` | `migraties/1160-marketing.sql:60` | `id`, `post_id`, `type`, `bytes`, `door`, `gemaakt` | lezen, toevoegen, wissen |
| `content_item` | `migraties/1141-content.sql:5` | `id`, `gebruiker_id`, `titel`, `soort`, `bytes`, `ontvangen`, `status`, `seconden`, `woorden`, `knippen`, `te_renderen`, `renders`, `bron_weg`, `fout_code`, `row_version`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1141-content.sql` | `migraties/1141-content.sql:1` |
| migratie `1160-marketing.sql` | `migraties/1160-marketing.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
