# DAT-24 De offerte als webpagina en de persoonlijke link

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De offerte als webpagina met bestanden, opmerkingen en het besluit van de klant, de upload in twee stappen, de meekijkers en de persoonlijke link met bezoeken, pogingen, toestellen, codes en mail.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1232-webofferte.sql`, `migraties/1253-webofferte-upload.sql`, `migraties/1287-offerte-meekijker.sql`, `migraties/1320-offerte-link.sql`, `migraties/1322-offerte-link-code.sql`. Later gewijzigd met ALTER TABLE in `migraties/1324-offerte-antwoord.sql:6` (per bestand de eerste regel).
- **Regels:**
  - Een webofferte wordt nooit gewist (`migraties/1232-webofferte.sql:79`). De bundel mag alleen één keer als vervangen worden gemarkeerd zolang zijn versie niet is uitgegeven (`migraties/1232-webofferte.sql:80-86`). Een besluit van de klant mag alleen één keer worden bevestigd (`migraties/1232-webofferte.sql:87-93`). Bestanden en opmerkingen veranderen nooit (`migraties/1232-webofferte.sql:94`).
  - Per webofferte is er hooguit één besluit van de soort `accept` (`migraties/1232-webofferte.sql:72`).
  - De app-rol heeft geen DELETE en geen TRUNCATE op de vier tabellen van de webofferte, op `offerte_web_upload` en op `offerte_link`, `offerte_link_poging` en `offerte_link_bezoek` (`migraties/1232-webofferte.sql:102`, `migraties/1253-webofferte-upload.sql:40`, `migraties/1320-offerte-link.sql:60`).
  - Bezoeken en pogingen van een link veranderen nooit; een link mag alleen één keer worden ingetrokken (`migraties/1320-offerte-link.sql:49-57`).
  - Een opmerking en een besluit hebben een gebruiker of een link als afzender (`migraties/1320-offerte-link.sql:44-46`).
- **Gegevens:** 12 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: klantportaal, webofferte.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1232-webofferte.sql:72-104`; `migraties/1320-offerte-link.sql:44-62`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `offerte_web` | `migraties/1232-webofferte.sql:11` | `id`, `offerte_id`, `versie`, `zip_sha256`, `zip_bytes`, `ref`, `hash`, `binding`, `valid_until`, `basis_cent`, `opties`, `geupload_door`, `geupload_op`, `vervangen` | lezen, toevoegen, wijzigen |
| `offerte_web_besluit` | `migraties/1232-webofferte.sql:49` | `id`, `web_id`, `soort`, `naam`, `org`, `email`, `account_email`, `email_afwijkend`, `opties`, `eenmalig_cent`, `terugkerend`, `hash`, `client_at`, `op`, `ip`, `ua`, `gebruiker_id`, `bevestigd_op`, `bevestigd_door` | lezen, toevoegen, wijzigen |
| `offerte_web_bestand` | `migraties/1232-webofferte.sql:29` | `web_id`, `pad`, `inhoud` | lezen, toevoegen, wijzigen |
| `offerte_web_opmerking` | `migraties/1232-webofferte.sql:36` | `id`, `web_id`, `sectie`, `naam`, `tekst`, `versie_label`, `email`, `gebruiker_id`, `op` | lezen, toevoegen, wijzigen |
| `offerte_web_upload` | `migraties/1253-webofferte-upload.sql:6` | `id`, `offerte_id`, `gebruiker_id`, `token_sha256`, `gemaakt_op`, `verloopt`, `zip`, `zip_sha256`, `zip_bytes`, `ontvangen_op`, `web_id`, `gepubliceerd_op` | lezen, toevoegen, wijzigen |
| `offerte_meekijker` | `migraties/1287-offerte-meekijker.sql:5` | `offerte_id`, `gebruiker_id`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_link` | `migraties/1320-offerte-link.sql:8` | `id`, `offerte_id`, `email`, `token_sha256`, `gemaakt_door`, `gemaakt`, `ingetrokken` | lezen, toevoegen, wijzigen |
| `offerte_link_bezoek` | `migraties/1320-offerte-link.sql:34` | `id`, `link_id`, `op`, `ip`, `ua` | lezen, toevoegen, wijzigen |
| `offerte_link_poging` | `migraties/1320-offerte-link.sql:27` | `link_id`, `op`, `gelukt` | lezen, toevoegen, wijzigen |
| `offerte_link_toestel` | `migraties/1320-offerte-link.sql:19` | `id`, `link_id`, `sessie_sha256`, `verloopt`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_link_code` | `migraties/1322-offerte-link-code.sql:8` | `link_id`, `hash`, `tot`, `pogingen` | alles (lezen, toevoegen, wijzigen, wissen) |
| `offerte_link_mail` | `migraties/1322-offerte-link-code.sql:15` | `id`, `link_id`, `stand`, `reden`, `gemaakt` | lezen, toevoegen, wijzigen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `offerte_web_slot` | `offerte_web` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:96` |
| `offerte_web_slot` | `offerte_web_besluit` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:99` |
| `offerte_web_slot` | `offerte_web_bestand` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:97` |
| `offerte_web_slot` | `offerte_web_opmerking` | BEFORE UPDATE OR DELETE | `offerte_web_slot` | `migraties/1232-webofferte.sql:98` |
| `offerte_web_upload_slot` | `offerte_web_upload` | BEFORE UPDATE OR DELETE | `offerte_web_upload_slot` | `migraties/1253-webofferte-upload.sql:35` |
| `offerte_link_slot` | `offerte_link` | BEFORE UPDATE OR DELETE | `offerte_link_slot` | `migraties/1320-offerte-link.sql:55` |
| `offerte_link_slot` | `offerte_link_bezoek` | BEFORE UPDATE OR DELETE | `offerte_link_slot` | `migraties/1320-offerte-link.sql:56` |
| `offerte_link_slot` | `offerte_link_poging` | BEFORE UPDATE OR DELETE | `offerte_link_slot` | `migraties/1320-offerte-link.sql:57` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `offerte_web_een` | `offerte_web` | `migraties/1232-webofferte.sql:27` |
| `offerte_web_besluit_een_akkoord` | `offerte_web_besluit` | `migraties/1232-webofferte.sql:72` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `offerte_link_slot` (elke definitie; de laatste geldt) | `migraties/1320-offerte-link.sql:49` |
| functie `offerte_web_slot` (elke definitie; de laatste geldt) | `migraties/1232-webofferte.sql:77` |
| functie `offerte_web_upload_slot` (elke definitie; de laatste geldt) | `migraties/1253-webofferte-upload.sql:23` |
| migratie `1232-webofferte.sql` | `migraties/1232-webofferte.sql:1` |
| migratie `1253-webofferte-upload.sql` | `migraties/1253-webofferte-upload.sql:1` |
| migratie `1287-offerte-meekijker.sql` | `migraties/1287-offerte-meekijker.sql:1` |
| migratie `1320-offerte-link.sql` | `migraties/1320-offerte-link.sql:1` |
| migratie `1322-offerte-link-code.sql` | `migraties/1322-offerte-link-code.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
