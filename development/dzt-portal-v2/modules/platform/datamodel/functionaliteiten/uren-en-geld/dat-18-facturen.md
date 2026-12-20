# DAT-18 Facturen en de overdracht naar de boekhouding

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De verkoopfacturen van het portaal met hun regels, de nummerteller, de mail waarmee een factuur is klaargezet, het archief van facturen uit Harvest en de tabellen die bijhouden wat naar de boekhouding ging.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/011-facturen.sql`, `migraties/015-factuur-mail-betaling.sql`, `migraties/801-exact.sql`, `migraties/1315-verkoop-exact.sql`, `migraties/1317-harvest-facturen.sql`, `migraties/1375-harvest-betaald-portaal.sql`. Later gewijzigd met ALTER TABLE in `migraties/017-ritten-export-factuur-amex.sql:31`, `migraties/023-care-contracten.sql:21`, `migraties/025-bonnen-doorbelasten.sql:4`, `migraties/1013-termijnen-en-verwijderen.sql:17`, `migraties/1318-harvest-factuur-ruw.sql:3`, `migraties/1339-factuur-annuleer-reden.sql:5` (per bestand de eerste regel).
- **Regels:**
  - Een factuur wordt nooit gewist: de trigger `factuur_slot` weigert elke DELETE (`migraties/011-facturen.sql:75-85`) en de app-rol heeft geen DELETE op `factuur` en `factuur_teller` (`migraties/011-facturen.sql:108`; `toets.mjs:732`).
  - Een factuur met de status `uitgegeven` of `geannuleerd` is onveranderlijk op een vaste lijst velden na. Die lijst is twee keer verruimd: eerst alleen de overdracht (`migraties/011-facturen.sql:78-81`), daarna ook de betaling (`migraties/015-factuur-mail-betaling.sql:14-26`), daarna ook `betaald_gezet` (`migraties/1375-harvest-betaald-portaal.sql:20-32`).
  - Alleen een uitgegeven factuur kan betaald zijn (`migraties/015-factuur-mail-betaling.sql:22-24`).
  - Het moment van op betaald zetten wordt door een trigger gevuld; zijn naam begint met `a_` zodat hij voor `factuur_slot` draait (`migraties/1375-harvest-betaald-portaal.sql:12-18`).
  - De regels van een factuur die geen concept is liggen vast; alleen `vrij` mag nog van onwaar naar waar (`migraties/011-facturen.sql:88-97`).
  - Het nummer komt uit een teller per jaar (`migraties/011-facturen.sql:72`).
  - Een offerte met akkoord wordt hooguit één keer gefactureerd, later per termijn: een unieke index op `offerte_id` (`migraties/015-factuur-mail-betaling.sql:11`) en op `offerte_id` met `termijn` (`migraties/1013-termijnen-en-verwijderen.sql:20-21`).
  - De app-rol kan in `harvest_factuur` niet wissen (`migraties/1317-harvest-facturen.sql:28`).
  - `exact_verzending`: alleen een rij met de stand `bezig` mag nog veranderen (`migraties/801-exact.sql:27-30`); dezelfde PDF komt hooguit één keer voor in de standen `bezig`, `concept` en `onbekend` (`migraties/801-exact.sql:24`). De app-rol mag er alleen vier kolommen in bijwerken (`migraties/801-exact.sql:34-36`).
  - `exact_bestemming` en `exact_verzending` hebben in de inventaris geen gebruik in de code; `CLAUDE.md:1135-1136` zegt dat niemand ze nog leest of schrijft.
- **Gegevens:** 9 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), financien, inkoop, klanten, klantportaal, orders, po, scripts, urenmcp, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/011-facturen.sql:1-22` en `:70-112`; `migraties/015-factuur-mail-betaling.sql:8-30`; `migraties/1375-harvest-betaald-portaal.sql:1-45`; `migraties/801-exact.sql` (helemaal); `migraties/1013-termijnen-en-verwijderen.sql:20-62`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `factuur` | `migraties/011-facturen.sql:22` | `id`, `klant_id`, `project_id`, `soort`, `credit_van`, `credit_herfactureren`, `status`, `nummer`, `datum`, `vervaldatum`, `btw_behandeling`, `btw_bp`, `omschrijving`, `referentie`, `row_version`, `gemaakt_door`, `gemaakt_op`, `uitgegeven_door`, `uitgegeven_op`, `snapshot`, `pdf`, `pdf_sha256`, `overdracht_status`, `overdracht_door`, `overdracht_op` | lezen, toevoegen, wijzigen |
| `factuur_regel` | `migraties/011-facturen.sql:52` | `id`, `factuur_id`, `volgorde`, `bron`, `uur_id`, `omschrijving`, `minuten`, `prijs_cent`, `bedrag_cent`, `afboek_reden`, `vrij` | alles (lezen, toevoegen, wijzigen, wissen) |
| `factuur_teller` | `migraties/011-facturen.sql:72` | `jaar`, `laatste` | lezen, toevoegen, wijzigen |
| `factuur_mail` | `migraties/015-factuur-mail-betaling.sql:29` | `id`, `factuur_id`, `gebruiker_id`, `aan`, `onderwerp`, `bestandsnaam`, `pdf_sha256`, `draft_id`, `status`, `reden`, `gemaakt_op`, `weg_gezien_op`, `verstuurd_op`, `message_id` | alles (lezen, toevoegen, wijzigen, wissen) |
| `factuur_exact` | `migraties/1315-verkoop-exact.sql:5` | `factuur_id`, `stand`, `reden`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `harvest_factuur` | `migraties/1317-harvest-facturen.sql:7` | `harvest_id`, `nummer`, `klant_id`, `klant_naam`, `onderwerp`, `status`, `datum`, `vervaldatum`, `betaald_op`, `valuta`, `totaal_cent`, `btw_cent`, `open_cent`, `referentie`, `regels`, `bijgewerkt` | lezen, toevoegen, wijzigen |
| `harvest_exact` | `migraties/1375-harvest-betaald-portaal.sql:34` | `harvest_id`, `stand`, `reden`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `exact_bestemming` | `migraties/801-exact.sql:2` | `soort`, `adres`, `stand`, `sinds` | lezen |
| `exact_verzending` | `migraties/801-exact.sql:10` | `sleutel`, `soort`, `stand`, `code`, `draft_id`, `bron_op`, `thread_id`, `nummer`, `pdf_sha256`, `bytes`, `op`, `concept_op` | lezen, toevoegen, wijzigen van een lijst kolommen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `factuur_slot` | `factuur` | BEFORE UPDATE OR DELETE | `factuur_slot` | `migraties/011-facturen.sql:85` |
| `a_factuur_betaald_gezet` | `factuur` | BEFORE UPDATE OF betaald_op | `factuur_betaald_gezet` | `migraties/1375-harvest-betaald-portaal.sql:18` |
| `factuur_regel_slot` | `factuur_regel` | BEFORE INSERT OR UPDATE OR DELETE | `factuur_regel_slot` | `migraties/011-facturen.sql:97` |
| `exact_verzending_eenmaal` | `exact_verzending` | BEFORE UPDATE | `exact_verzending_eenmaal` | `migraties/801-exact.sql:30` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `factuur_offerte_eenmaal` | `factuur` | `migraties/015-factuur-mail-betaling.sql:11` |
| `factuur_offerte_eenmaal` | `factuur` | `migraties/1013-termijnen-en-verwijderen.sql:20` |
| `factuur_regel_uur_eenmaal` | `factuur_regel` | `migraties/011-facturen.sql:67` |
| `factuur_regel_rit_eenmaal` | `factuur_regel` | `migraties/017-ritten-export-factuur-amex.sql:36` |
| `factuur_regel_care_eenmaal` | `factuur_regel` | `migraties/023-care-contracten.sql:23` |
| `factuur_regel_bon_eenmaal` | `factuur_regel` | `migraties/025-bonnen-doorbelasten.sql:8` |
| `factuur_mail_een_klaar` | `factuur_mail` | `migraties/015-factuur-mail-betaling.sql:45` |
| `exact_verzending_pdf_eenmaal` | `exact_verzending` | `migraties/801-exact.sql:24` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `exact_verzending_eenmaal` (elke definitie; de laatste geldt) | `migraties/801-exact.sql:27` |
| functie `factuur_betaald_gezet` (elke definitie; de laatste geldt) | `migraties/1375-harvest-betaald-portaal.sql:12` |
| functie `factuur_regel_slot` (elke definitie; de laatste geldt) | `migraties/011-facturen.sql:88` |
| functie `factuur_slot` (elke definitie; de laatste geldt) | `migraties/011-facturen.sql:75`, `migraties/015-factuur-mail-betaling.sql:14`, `migraties/1375-harvest-betaald-portaal.sql:20` |
| migratie `011-facturen.sql` | `migraties/011-facturen.sql:1` |
| migratie `015-factuur-mail-betaling.sql` | `migraties/015-factuur-mail-betaling.sql:1` |
| migratie `801-exact.sql` | `migraties/801-exact.sql:1` |
| migratie `1315-verkoop-exact.sql` | `migraties/1315-verkoop-exact.sql:1` |
| migratie `1317-harvest-facturen.sql` | `migraties/1317-harvest-facturen.sql:1` |
| migratie `1375-harvest-betaald-portaal.sql` | `migraties/1375-harvest-betaald-portaal.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
