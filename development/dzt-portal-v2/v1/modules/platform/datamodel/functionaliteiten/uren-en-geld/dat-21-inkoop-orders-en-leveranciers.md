# DAT-21 Inkoop, orders en leveranciers

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Inkoopfacturen uit de mail met hun betaalgegevens, inkooporders, wat er onderweg en binnen is, pakbonnen, zendingen en de leveranciers met hun contacten.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1059-inkoopfactuur.sql`, `migraties/1136-po.sql`, `migraties/1157-orders-inkoopstatus.sql`, `migraties/1189-klantportaal.sql`, `migraties/1234-inkoop-betalen.sql`, `migraties/1260-ontvangst.sql`, `migraties/1301-pakbon.sql`, `migraties/1314-inkoop-exact.sql`, `migraties/1410-inkooporder.sql`, `migraties/1587-leveranciers.sql`. Later gewijzigd met ALTER TABLE in `migraties/1233-inkoop-label.sql:5`, `migraties/1235-inkoop-pdf.sql:3`, `migraties/1261-ontvangst-digitaal.sql:4`, `migraties/1313-pakbon-getekend.sql:5`, `migraties/1331-project-auto.sql:64`, `migraties/1337-pakbon-taal.sql:3`, `migraties/1338-po-factuurvoorstel.sql:5`, `migraties/1352-verbeterpunten-migraties-3.sql:9`, `migraties/1448-inkoop-label-verplaatst.sql:6` (per bestand de eerste regel).
- **Regels:**
  - De migratie trekt voor de app-rol UPDATE en DELETE op `pakbon` in (`migraties/1301-pakbon.sql:25`); daarna krijgt de rol UPDATE op een lijst kolommen terug (`migraties/1301-pakbon.sql:26`, `migraties/1313-pakbon-getekend.sql:8`).
  - De migratie trekt voor de app-rol UPDATE en DELETE op `inkooporder` in (`migraties/1410-inkooporder.sql:32`); daarna krijgt de rol UPDATE op een lijst kolommen terug (`migraties/1410-inkooporder.sql:33`).
  - De app-rol kan in `leverancier` en `leverancier_contact` niet wissen; het commentaar noemt `actief = false` als vervanging (`migraties/1587-leveranciers.sql:82`).
  - Een foto in `ontvangst` is hooguit 4.000.000 bytes voor nieuwe rijen; de regel is toegevoegd als NOT VALID (`migraties/1352-verbeterpunten-migraties-3.sql:8-9`).
  - De server laadt de leveranciers bij de start uit de tabel (`server.mjs:1708-1709`).
- **Gegevens:** 11 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), financien, inkoop, inkooporder, kantoor, klanten, klantportaal, licentie, mail, ontvangst, orders, pakbon, po, regels, scripts.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1352-verbeterpunten-migraties-3.sql` (helemaal). De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `inkoopfactuur` | `migraties/1059-inkoopfactuur.sql:6` | `id`, `bericht_id`, `thread_id`, `leverancier`, `van_domein`, `onderwerp`, `ontvangen_op`, `bijlagen`, `bedrag_cent`, `klant_id`, `project_id`, `bron`, `schaduw`, `status`, `gecontroleerd_door`, `gecontroleerd_op`, `betaald_door`, `betaald_op`, `row_version`, `gemaakt_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `inkoop_leverancier` | `migraties/1234-inkoop-betalen.sql:17` | `sleutel`, `iban`, `tenaamstelling`, `bevestigd_door`, `bevestigd_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `inkoop_exact` | `migraties/1314-inkoop-exact.sql:9` | `id`, `inkoop_id`, `bron`, `stand`, `reden`, `label`, `door`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `po_order` | `migraties/1136-po.sql:5` | `id`, `bericht_id`, `stand`, `po_nummer`, `klant`, `bedrag_cent`, `offerte_bron`, `offerte_id`, `offerte_nr`, `factuur_id`, `factuur_nr`, `quote_nr`, `draft_id`, `todo_id`, `verschillen`, `code`, `pogingen`, `gemaakt_op`, `gewijzigd_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `inkooporder` | `migraties/1410-inkooporder.sql:5` | `id`, `nummer`, `project_id`, `stap_id`, `leverancier`, `offerte_leverancier`, `leverdatum`, `afleveradres`, `adres_kantoor`, `opmerking`, `regels`, `taal`, `pdf`, `drive_bestand_id`, `orderstatus_voor`, `gemaakt_door`, `gemaakt`, `ingetrokken_op`, `ingetrokken_door` | lezen, toevoegen, wijzigen van een lijst kolommen |
| `order_inkoop_actie` | `migraties/1157-orders-inkoopstatus.sql:4` | `id`, `sleutel`, `stap_id`, `offerte_id`, `trigger`, `van`, `naar`, `stand`, `code`, `op` | lezen, toevoegen, wijzigen |
| `leverancier` | `migraties/1587-leveranciers.sql:6` | `id`, `naam`, `merken`, `website`, `klantnummer`, `notitie`, `actief`, `gewijzigd_door`, `gewijzigd_op` | lezen, toevoegen, wijzigen |
| `leverancier_contact` | `migraties/1587-leveranciers.sql:18` | `id`, `leverancier_id`, `naam`, `rol`, `email`, `telefoon`, `aanhef`, `prijsaanvraag`, `bron_soort`, `bron`, `actief`, `gewijzigd_door`, `gewijzigd_op` | lezen, toevoegen, wijzigen |
| `ontvangst` | `migraties/1260-ontvangst.sql:6` | `id`, `stap_id`, `thread_id`, `bron`, `stand`, `titel`, `leverancier`, `vervoerder`, `verwacht`, `van_status`, `binnen_op`, `binnen_door`, `foto`, `foto_soort`, `opmerking`, `gemeld`, `gemaakt` | lezen, toevoegen, wijzigen |
| `pakbon` | `migraties/1301-pakbon.sql:5` | `id`, `nummer`, `project_id`, `klant_id`, `datum`, `afleveradres`, `opmerking`, `regels`, `document_id`, `gemaakt_door`, `gemaakt` | lezen, toevoegen, wijzigen van een lijst kolommen |
| `zending` | `migraties/1189-klantportaal.sql:52` | `id`, `offerte_id`, `omschrijving`, `vervoerder`, `tracking`, `besteld_op`, `bevestigd_op`, `verzonden_op`, `verwacht_op`, `geleverd_op`, `geinstalleerd_op`, `bron`, `extern_id`, `row_version`, `gewijzigd` | lezen, toevoegen, wijzigen |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `inkoop_exact_een` | `inkoop_exact` | `migraties/1314-inkoop-exact.sql:20` |
| `leverancier_contact_aan` | `leverancier_contact` | `migraties/1587-leveranciers.sql:34` |
| `leverancier_contact_email` | `leverancier_contact` | `migraties/1587-leveranciers.sql:35` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1059-inkoopfactuur.sql` | `migraties/1059-inkoopfactuur.sql:1` |
| migratie `1136-po.sql` | `migraties/1136-po.sql:1` |
| migratie `1157-orders-inkoopstatus.sql` | `migraties/1157-orders-inkoopstatus.sql:1` |
| migratie `1189-klantportaal.sql` | `migraties/1189-klantportaal.sql:1` |
| migratie `1234-inkoop-betalen.sql` | `migraties/1234-inkoop-betalen.sql:1` |
| migratie `1260-ontvangst.sql` | `migraties/1260-ontvangst.sql:1` |
| migratie `1301-pakbon.sql` | `migraties/1301-pakbon.sql:1` |
| migratie `1314-inkoop-exact.sql` | `migraties/1314-inkoop-exact.sql:1` |
| migratie `1410-inkooporder.sql` | `migraties/1410-inkooporder.sql:1` |
| migratie `1587-leveranciers.sql` | `migraties/1587-leveranciers.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
