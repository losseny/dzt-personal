# DAT-27 Klanten: documenten, contacten en dossier

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De rapporten en documenten op de klantkaart met hun versies, de contactpersonen, het signaal van een nieuwe klant, het klantdossier uit notities en de pagina's uit het CRM.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1007-klantdossier.sql`, `migraties/1021-klant-document.sql`, `migraties/1216-crm.sql`, `migraties/1275-reisbudget-verslag-web.sql`, `migraties/1283-klantprofiel-en-contacten.sql`, `migraties/1395-nieuwe-klant-signaal.sql`. Later gewijzigd met ALTER TABLE in `migraties/1053-dossier-oppakker.sql:4`, `migraties/1056-verslag.sql:19`, `migraties/1221-care-rapport.sql:38`, `migraties/1229-oplevering.sql:43`, `migraties/1246-klant-document-html.sql:4`, `migraties/1280-offerte-kans-koppelen.sql:25`, `migraties/1301-pakbon.sql:21`, `migraties/1316-voortgang.sql:36`, `migraties/1430-klantstand-en-zicht.sql:11` (per bestand de eerste regel).
- **Regels:**
  - Een klantdocument heeft een zicht `openbaar`, `intern` of `vertrouwelijk`. Bestaande rijen werden `openbaar`; een nieuwe rij begint op `intern` (`migraties/1430-klantstand-en-zicht.sql:11-12`).
  - Een trigger zet het zicht van een nieuw document op `openbaar` als de bron `care`, `oplevering`, `pakbon` of `voortgang` is (`migraties/1430-klantstand-en-zicht.sql:13-19`).
- **Gegevens:** 7 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), care, kantoor, ketens, klanten, klantportaal, mail, oplevering, pakbon, team, urenmcp, verslag, voortgang, werk, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/1430-klantstand-en-zicht.sql:8-19`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `klant_document` | `migraties/1021-klant-document.sql:7` | `id`, `klant_id`, `project_id`, `soort`, `titel`, `datum`, `pdf`, `pdf_sha256`, `bron`, `gemaakt_door`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_document_versie` | `migraties/1275-reisbudget-verslag-web.sql:14` | `id`, `document_id`, `html`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_contact` | `migraties/1283-klantprofiel-en-contacten.sql:7` | `id`, `klant_id`, `props`, `url`, `gemaakt`, `bewerkt`, `weg` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant_signaal` | `migraties/1395-nieuwe-klant-signaal.sql:6` | `sleutel`, `keuze`, `klant_id`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `dossier_item` | `migraties/1007-klantdossier.sql:6` | `id`, `klant_id`, `project_id`, `soort`, `bron`, `sleutel`, `tekst`, `uitleg`, `wie`, `deadline`, `antwoord`, `stand`, `bron_notitie_id`, `gemaakt_op`, `gewijzigd_op`, `besloten_op`, `notion_id`, `notion_op`, `notion_fout` | alles (lezen, toevoegen, wijzigen, wissen) |
| `dossier_notion` | `migraties/1007-klantdossier.sql:31` | `klant_id`, `page_id`, `blok_id`, `hash`, `op`, `fout` | alles (lezen, toevoegen, wijzigen, wissen) |
| `crm_pagina` | `migraties/1216-crm.sql:8` | `id`, `bron`, `props`, `url`, `gemaakt`, `bewerkt`, `weg`, `uit_notion` | alles (lezen, toevoegen, wijzigen, wissen) |

## Triggers

| Trigger | Op tabel | Moment | Functie | Vindplaats |
|---|---|---|---|---|
| `klant_document_zicht` | `klant_document` | BEFORE INSERT | `klant_document_zicht` | `migraties/1430-klantstand-en-zicht.sql:19` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| functie `klant_document_zicht` (elke definitie; de laatste geldt) | `migraties/1430-klantstand-en-zicht.sql:13` |
| migratie `1007-klantdossier.sql` | `migraties/1007-klantdossier.sql:1` |
| migratie `1021-klant-document.sql` | `migraties/1021-klant-document.sql:1` |
| migratie `1216-crm.sql` | `migraties/1216-crm.sql:1` |
| migratie `1275-reisbudget-verslag-web.sql` | `migraties/1275-reisbudget-verslag-web.sql:1` |
| migratie `1283-klantprofiel-en-contacten.sql` | `migraties/1283-klantprofiel-en-contacten.sql:1` |
| migratie `1395-nieuwe-klant-signaal.sql` | `migraties/1395-nieuwe-klant-signaal.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
