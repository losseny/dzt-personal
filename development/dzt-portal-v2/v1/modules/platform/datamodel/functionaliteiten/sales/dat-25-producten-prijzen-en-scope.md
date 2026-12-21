# DAT-25 Producten, prijzen en scope

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De productdatabase met de prijzen per datum, foto en specificaties, de prijsregels met hun historie, de rol van een product en de scope en levering per project.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/013-producten.sql`, `migraties/981-productmedia.sql`, `migraties/1328-scope-levering.sql`, `migraties/1586-productdatabase.sql`. Later gewijzigd met ALTER TABLE in `migraties/983-notion-producten.sql:9` (per bestand de eerste regel).
- **Regels:**
  - `product_prijs` is alleen toevoegen: een trigger weigert UPDATE en DELETE en de app-rol heeft die rechten niet (`migraties/013-producten.sql:29`, `migraties/013-producten.sql:37`; `toets.mjs:1629`). De app-rol kan een product niet wissen (`migraties/013-producten.sql:38`).
  - Een prijsregel is van de soort `opslag`, `msrp` of `vast`; een opslag ligt tussen 100 en 300 en een korting tussen 0 en 90 (`migraties/1586-productdatabase.sql:24-33`).
  - Elke toevoeging of wijziging van een prijsregel schrijft een rij in `prijsregel_historie` (`migraties/1586-productdatabase.sql:45-51`); die tabel is alleen toevoegen (`migraties/1586-productdatabase.sql:52`, `migraties/1586-productdatabase.sql:153`; `toets.mjs:1704`).
  - De app-rol kan een prijsregel en een productrol niet wissen (`migraties/1586-productdatabase.sql:154`).
  - Migratie 1586 vult rol en regel van bestaande producten uit een tijdelijke tabel en verwijdert die tabel daarna (`migraties/1586-productdatabase.sql:97-148`). De regels van die omzetting zijn niet gelezen.
- **Gegevens:** 10 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), huisstijl, orders, scope, vraagdzt, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1586-productdatabase.sql:20-56` en `:148-158`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `product` | `migraties/013-producten.sql:5` | `id`, `code`, `naam`, `fabrikant`, `soort`, `eenheid`, `notitie`, `actief` | lezen, toevoegen, wijzigen |
| `product_prijs` | `migraties/013-producten.sql:16` | `id`, `product_id`, `inkoop_cent`, `verkoop_cent`, `leverancier`, `bron`, `geldig_vanaf`, `gemaakt_door`, `gemaakt_op` | lezen, toevoegen |
| `product_media` | `migraties/981-productmedia.sql:5` | `product_id`, `foto`, `foto_type`, `foto_bron`, `specs`, `datasheet_url`, `gewijzigd_door`, `gewijzigd_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `prijsregel` | `migraties/1586-productdatabase.sql:24` | `code`, `naam`, `soort`, `opslag_pct`, `korting_pct`, `gewijzigd_door`, `gewijzigd_op` | lezen, toevoegen, wijzigen |
| `prijsregel_historie` | `migraties/1586-productdatabase.sql:34` | `id`, `code`, `naam`, `soort`, `opslag_pct`, `korting_pct`, `door`, `op` | lezen, toevoegen |
| `product_rol` | `migraties/1586-productdatabase.sql:67` | `code`, `naam`, `soort`, `prijsregel` | lezen, toevoegen, wijzigen |
| `scope_product` | `migraties/1328-scope-levering.sql:7` | `id`, `project_id`, `product_id`, `categorie`, `model`, `omschrijving`, `verkoop_cent`, `kost_org_cent`, `kost_cent`, `basis_aantal`, `basis_reserve`, `opmerking`, `volgorde` | alles (lezen, toevoegen, wijzigen, wissen) |
| `scope_wijziging` | `migraties/1328-scope-levering.sql:25` | `id`, `project_id`, `wijziging_id`, `datum`, `co_ref`, `product_id`, `omschrijving`, `delta`, `delta_reserve`, `prijs_cent`, `status`, `akkoord_door`, `opmerking`, `volgorde` | alles (lezen, toevoegen, wijzigen, wissen) |
| `scope_levering` | `migraties/1328-scope-levering.sql:45` | `project_id`, `product_id`, `leverancier`, `verzonden`, `voorraad`, `besteld_open`, `gewicht_g`, `opmerking` | alles (lezen, toevoegen, wijzigen, wissen) |
| `scope_import` | `migraties/1328-scope-levering.sql:59` | `id`, `project_id`, `bestand`, `producten`, `wijzigingen`, `door`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `product_prijs_alleen_toevoegen` | `product_prijs` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/013-producten.sql:29` |
| `prijsregel_bewaar` | `prijsregel` | AFTER INSERT OR UPDATE | `prijsregel_bewaar` | `migraties/1586-productdatabase.sql:51` |
| `prijsregel_historie_alleen_toevoegen` | `prijsregel_historie` | BEFORE UPDATE OR DELETE | `alleen_toevoegen` | `migraties/1586-productdatabase.sql:52` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `alleen_toevoegen` (elke definitie; de laatste geldt) | `migraties/004-audit-en-idempotentie.sql:14` |
| functie `prijsregel_bewaar` (elke definitie; de laatste geldt) | `migraties/1586-productdatabase.sql:45` |
| migratie `013-producten.sql` | `migraties/013-producten.sql:1` |
| migratie `981-productmedia.sql` | `migraties/981-productmedia.sql:1` |
| migratie `1328-scope-levering.sql` | `migraties/1328-scope-levering.sql:1` |
| migratie `1586-productdatabase.sql` | `migraties/1586-productdatabase.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
