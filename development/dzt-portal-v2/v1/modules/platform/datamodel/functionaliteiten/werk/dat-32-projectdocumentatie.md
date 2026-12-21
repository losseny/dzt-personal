# DAT-32 Projectdocumentatie

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De documentatie per project: apparaten, foto's, tekeningen met pinnen, kabels, vervangingen, engineering, punten en versies, plus de tabellen van de documentatie voor het product van DZT zelf.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1138-projectdoc.sql`, `migraties/1143-projectdoc-foto.sql`, `migraties/1144-projectdoc-modelfoto.sql`, `migraties/1145-projectdoc-tekening.sql`, `migraties/1189-klantportaal.sql`, `migraties/1220-projectdoc-plekken.sql`, `migraties/1226-projectdoc-engineering.sql`, `migraties/1420-projectdoc-punten.sql`, `migraties/1425-neryx-documentatie.sql`. Later gewijzigd met ALTER TABLE in `migraties/1197-projectdoc-toegang.sql:5`, `migraties/1228-projectdoc-kabel.sql:9`, `migraties/1319-mijndzt-klopt.sql:5`, `migraties/1359-project-alias-doc-geinstalleerd.sql:7` (per bestand de eerste regel).
- **Regels:**
  - De app-rol krijgt op de tabellen van de projectdocumentatie eerst alle rechten ingetrokken en daarna een eigen lijst terug (`migraties/1138-projectdoc.sql:31`, `migraties/1143-projectdoc-foto.sql:20`, `migraties/1144-projectdoc-modelfoto.sql:13`, `migraties/1145-projectdoc-tekening.sql:26`, `migraties/1189-klantportaal.sql:76`, `migraties/1220-projectdoc-plekken.sql:25`, `migraties/1226-projectdoc-engineering.sql:15`).
  - De app-rol kan in `neryx_box` niet toevoegen en niet wissen (`migraties/1425-neryx-documentatie.sql:38`).
- **Gegevens:** 12 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), beveiliging, kantoorscherm, klanten, klantportaal, licentie, neryx, scripts, urenmcp, voortgang, vraagdzt, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `projectdoc` | `migraties/1138-projectdoc.sql:6` | `id`, `project_id`, `soort`, `naam`, `tag`, `dek`, `locatie`, `merk`, `model`, `serie`, `ip`, `login`, `wachtwoord`, `beugel`, `stand`, `notitie`, `link`, `row_version`, `gewijzigd_door`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_foto` | `migraties/1143-projectdoc-foto.sql:8` | `id`, `projectdoc_id`, `foto`, `soort`, `onderschrift`, `door`, `gemaakt` | lezen, toevoegen, wissen |
| `projectdoc_modelfoto` | `migraties/1144-projectdoc-modelfoto.sql:4` | `sleutel`, `foto`, `soort`, `door`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_tekening` | `migraties/1145-projectdoc-tekening.sql:5` | `id`, `project_id`, `naam`, `dek`, `beeld`, `soort`, `door`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_pin` | `migraties/1145-projectdoc-tekening.sql:17` | `tekening_id`, `projectdoc_id`, `x`, `y` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_kabel` | `migraties/1189-klantportaal.sql:31` | `id`, `project_id`, `nummer`, `soort`, `van_id`, `naar_id`, `poort`, `lengte_m`, `lengte_geraamd`, `gepland`, `revisie`, `opmerking`, `bron`, `row_version`, `gewijzigd_door`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_vervanging` | `migraties/1220-projectdoc-plekken.sql:6` | `id`, `projectdoc_id`, `datum`, `oud_merk`, `oud_model`, `oud_serie`, `nieuw_merk`, `nieuw_model`, `nieuw_serie`, `reden`, `ticket`, `door` | lezen, toevoegen |
| `projectdoc_engineering` | `migraties/1226-projectdoc-engineering.sql:5` | `project_id`, `kabels`, `producten`, `bron`, `door`, `gewijzigd` | lezen, toevoegen, wijzigen |
| `projectdoc_punt` | `migraties/1420-projectdoc-punten.sql:5` | `id`, `project_id`, `nr`, `naam`, `dek`, `plek`, `status`, `volgende_stap`, `notitie`, `kenmerken`, `row_version`, `gewijzigd_door`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_versie` | `migraties/1420-projectdoc-punten.sql:27` | `id`, `tabel`, `rij_id`, `oud`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `neryx_box` | `migraties/1425-neryx-documentatie.sql:8` | `id`, `project_id`, `label`, `hash`, `actief`, `laatst_gezien` | lezen, wijzigen |
| `neryx_waarneming` | `migraties/1425-neryx-documentatie.sql:23` | `id`, `box_id`, `soort`, `sleutel`, `projectdoc_id`, `gegevens`, `status`, `eerst`, `laatst`, `afgehandeld_door` | alles (lezen, toevoegen, wijzigen, wissen) |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `neryx_waarneming_open` | `neryx_waarneming` | `migraties/1425-neryx-documentatie.sql:35` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1138-projectdoc.sql` | `migraties/1138-projectdoc.sql:1` |
| migratie `1143-projectdoc-foto.sql` | `migraties/1143-projectdoc-foto.sql:1` |
| migratie `1144-projectdoc-modelfoto.sql` | `migraties/1144-projectdoc-modelfoto.sql:1` |
| migratie `1145-projectdoc-tekening.sql` | `migraties/1145-projectdoc-tekening.sql:1` |
| migratie `1189-klantportaal.sql` | `migraties/1189-klantportaal.sql:1` |
| migratie `1220-projectdoc-plekken.sql` | `migraties/1220-projectdoc-plekken.sql:1` |
| migratie `1226-projectdoc-engineering.sql` | `migraties/1226-projectdoc-engineering.sql:1` |
| migratie `1420-projectdoc-punten.sql` | `migraties/1420-projectdoc-punten.sql:1` |
| migratie `1425-neryx-documentatie.sql` | `migraties/1425-neryx-documentatie.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
