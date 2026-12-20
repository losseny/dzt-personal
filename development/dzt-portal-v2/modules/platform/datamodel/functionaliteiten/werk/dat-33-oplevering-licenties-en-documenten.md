# DAT-33 Oplevering, licenties en documenten

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De oplevering per project met zijn punten en het online akkoord, de licenties met hun berichten en herinneringen, de documenten per project met hun kopie en de documenten in de huisstijl.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1191-documenten.sql`, `migraties/1229-oplevering.sql`, `migraties/1290-oplevering-akkoord.sql`, `migraties/1331-project-auto.sql`, `migraties/1340-mcp-stijl.sql`, `migraties/1470-licenties-overzicht.sql`, `migraties/1495-licentie-mail.sql`. Later gewijzigd met ALTER TABLE in `migraties/1289-oplevering-zonder-handtekening.sql:5`, `migraties/1359-project-alias-doc-geinstalleerd.sql:17`, `migraties/1490-licentie-addon-slc.sql:4`, `migraties/1500-licentie-care-melding.sql:4` (per bestand de eerste regel).
- **Regels:**
  - Een akkoord op een oplevering is onveranderlijk en wordt nooit gewist: de trigger weigert elke UPDATE en DELETE (`migraties/1290-oplevering-akkoord.sql:60-62`). Per project en moment van vastleggen is er hooguit één akkoord (`migraties/1290-oplevering-akkoord.sql:57`).
  - De migratie geeft op `oplevering_akkoord` lezen en toevoegen en trekt op de vier tabellen van het akkoord DELETE en TRUNCATE in (`migraties/1290-oplevering-akkoord.sql:68-72`). UPDATE uit de standaardrechten wordt niet ingetrokken; de trigger weigert hem.
  - De app-rol kan een oplevering en een opleverpunt niet wissen (`migraties/1229-oplevering.sql:47`).
  - De app-rol kan een document in de huisstijl niet wijzigen, wissen of leegmaken (`migraties/1340-mcp-stijl.sql:32`).
  - De vlag `oplevering.akkoord.mail` begint op uit (`migraties/1290-oplevering-akkoord.sql:64-66`).
- **Gegevens:** 13 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: documenten, huisstijl, klanten, klantportaal, licentie, mail, oplevering, scripts, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1290-oplevering-akkoord.sql:56-74`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `oplevering` | `migraties/1229-oplevering.sql:11` | `project_id`, `aan`, `opmerking`, `getekend_op`, `getekend_naam`, `getekend_namens`, `handtekening`, `opgeleverd_door`, `snapshot`, `document_id`, `gemaakt` | lezen, toevoegen, wijzigen |
| `oplevering_punt` | `migraties/1229-oplevering.sql:27` | `id`, `project_id`, `sleutel`, `titel`, `groep`, `mee`, `uitkomst`, `opmerking`, `gewijzigd`, `gewijzigd_door` | lezen, toevoegen, wijzigen |
| `oplevering_uitnodiging` | `migraties/1290-oplevering-akkoord.sql:10` | `id`, `project_id`, `klant_id`, `vastgelegd_op`, `email`, `token_sha256`, `verloopt`, `ingetrokken`, `sessie_sha256`, `sessie_tot`, `gemaakt`, `gemaakt_door` | lezen, toevoegen, wijzigen |
| `oplevering_akkoordcode` | `migraties/1290-oplevering-akkoord.sql:26` | `id`, `uitnodiging_id`, `code_sha256`, `verloopt`, `pogingen`, `gebruikt`, `gemaakt` | lezen, toevoegen, wijzigen |
| `oplevering_mail` | `migraties/1290-oplevering-akkoord.sql:36` | `id`, `uitnodiging_id`, `soort`, `stand`, `reden`, `gemaakt` | lezen, toevoegen, wijzigen |
| `oplevering_akkoord` | `migraties/1290-oplevering-akkoord.sql:45` | `id`, `project_id`, `uitnodiging_id`, `klant_id`, `vastgelegd_op`, `naam`, `email`, `ip`, `user_agent`, `op`, `document_id` | lezen, toevoegen, wijzigen |
| `licentie` | `migraties/1331-project-auto.sql:33` | `id`, `slc`, `product`, `aantal`, `care_van`, `care_tot`, `op_naam`, `klant_id`, `project_id`, `koppeling`, `kandidaten`, `actueel`, `bron_bericht`, `bron_bestand`, `bron_datum`, `gezien_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `licentie_bericht` | `migraties/1331-project-auto.sql:56` | `bericht`, `code`, `gelezen` | alles (lezen, toevoegen, wijzigen, wissen) |
| `licentie_herinnering` | `migraties/1470-licenties-overzicht.sql:12` | `slc`, `care_tot`, `drempel`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `licentie_mail` | `migraties/1495-licentie-mail.sql:4` | `slc`, `care_tot`, `drempel`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `documenten` | `migraties/1191-documenten.sql:8` | `id`, `project_id`, `taak_id`, `ticket_id`, `titel`, `soort`, `status`, `versie`, `drive_file_id`, `url`, `mime_type`, `bron`, `extern_id`, `aangemaakt_door`, `via_claude`, `created_at`, `updated_at`, `row_version`, `kopie_stand`, `kopie_op` | lezen, toevoegen, wijzigen |
| `document_kopie` | `migraties/1191-documenten.sql:37` | `document_id`, `bytes`, `sha256`, `mime_type`, `drive_versie`, `opgehaald` | lezen, toevoegen, wijzigen |
| `stijl_document` | `migraties/1340-mcp-stijl.sql:6` | `id`, `reeks`, `versie`, `gemaakt_door`, `klant_id`, `project_id`, `soort`, `lezer`, `taal`, `titel`, `spec`, `html`, `pdf`, `pdf_sha256`, `paginas`, `controle`, `groen`, `via_claude`, `gemaakt` | lezen, toevoegen |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `oplevering_akkoord_slot` | `oplevering_akkoord` | BEFORE UPDATE OR DELETE | `oplevering_akkoord_slot` | `migraties/1290-oplevering-akkoord.sql:62` |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `licentie_een_actueel` | `licentie` | `migraties/1331-project-auto.sql:54` |
| `documenten_extern` | `documenten` | `migraties/1191-documenten.sql:31` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `oplevering_akkoord_slot` (elke definitie; de laatste geldt) | `migraties/1290-oplevering-akkoord.sql:60` |
| migratie `1191-documenten.sql` | `migraties/1191-documenten.sql:1` |
| migratie `1229-oplevering.sql` | `migraties/1229-oplevering.sql:1` |
| migratie `1290-oplevering-akkoord.sql` | `migraties/1290-oplevering-akkoord.sql:1` |
| migratie `1331-project-auto.sql` | `migraties/1331-project-auto.sql:1` |
| migratie `1340-mcp-stijl.sql` | `migraties/1340-mcp-stijl.sql:1` |
| migratie `1470-licenties-overzicht.sql` | `migraties/1470-licenties-overzicht.sql:1` |
| migratie `1495-licentie-mail.sql` | `migraties/1495-licentie-mail.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
