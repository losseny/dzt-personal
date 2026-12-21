# DAT-22 Sales: kansen, opvolgen, leads en aanvragen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De kansen (`deal`) met hun acties, contacten, notities en historie, de opvolging, de leads en de aanvragen van de website.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/001-basis.sql`, `migraties/203-kantoor-lead.sql`, `migraties/504-opvolgen.sql`, `migraties/1065-acquisitie.sql`, `migraties/1166-saleskansen.sql`, `migraties/1225-webaanvraag.sql`, `migraties/1613-webaanvraag-afgekeurd.sql`. Later gewijzigd met ALTER TABLE in `migraties/002-geld-en-minuten.sql:11`, `migraties/205-kantoor-lead-vervolg.sql:6`, `migraties/1070-sales-db.sql:5`, `migraties/1167-saleskans-partner.sql:3` (per bestand de eerste regel).
- **Regels:**
  - Een kans hoort bij een klant en heeft een fase uit een vaste lijst (`migraties/001-basis.sql:91-103`).
  - De waarde van een kans staat in hele centen; de kolom in euro is in migratie 002 omgerekend en verwijderd (`migraties/002-geld-en-minuten.sql:11-13`).
  - De vlag `sales.eigen_pipeline` begint op uit (`migraties/006-koppelingen-en-flags.sql:8-9`).
  - De app-rol kan notities, historie en contacten van een kans niet wijzigen of wissen en kan een kans en een actie niet wissen (`migraties/1166-saleskansen.sql:95-96`).
- **Gegevens:** 12 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), acquisitie, dag, financien, kantoor, klanten, opvolgen, salesdb, scripts, strategie, webaanvraag.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/001-basis.sql` (helemaal); `migraties/002-geld-en-minuten.sql` (helemaal). De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `deal` | `migraties/001-basis.sql:91` | `id`, `klant_id`, `naam`, `fase`, `waarde`, `verwacht`, `eigenaar_id`, `notitie`, `project_id`, `gemaakt`, `gewijzigd` | lezen, toevoegen, wijzigen |
| `deal_opvolging` | `migraties/504-opvolgen.sql:4` | `id`, `deal_id`, `soort`, `van`, `naar`, `tot`, `extern_id`, `door`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `deal_actie` | `migraties/1166-saleskansen.sql:41` | `id`, `deal_id`, `actie`, `deadline`, `status`, `notion_id`, `door`, `gemaakt`, `klaar_op` | lezen, toevoegen, wijzigen |
| `deal_contact` | `migraties/1166-saleskansen.sql:55` | `id`, `deal_id`, `op`, `soort`, `notitie`, `door`, `gemaakt` | lezen, toevoegen |
| `deal_historie` | `migraties/1166-saleskansen.sql:76` | `id`, `deal_id`, `actie`, `veld`, `oud`, `nieuw`, `auteur`, `gebruiker_id`, `op` | lezen, toevoegen |
| `deal_notitie` | `migraties/1166-saleskansen.sql:67` | `id`, `deal_id`, `tekst`, `auteur`, `gebruiker_id`, `gemaakt` | lezen, toevoegen |
| `kantoor_lead` | `migraties/203-kantoor-lead.sql:5` | `id`, `profiel`, `naam`, `functie`, `bedrijf`, `markt`, `bron`, `waarom`, `notitie`, `status`, `reden`, `op`, `besloten_op`, `verstuurd_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `acquisitie_bewijs` | `migraties/1065-acquisitie.sql:23` | `id`, `titel`, `klant_id`, `scope`, `status`, `toelichting`, `bron_url`, `bron_datum`, `op`, `status_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `acquisitie_feit` | `migraties/1065-acquisitie.sql:8` | `id`, `categorie`, `sleutel`, `tekst`, `status`, `bron_url`, `bron_titel`, `bron_datum`, `op`, `besloten_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `acquisitie_lead` | `migraties/1065-acquisitie.sql:37` | `lead_id`, `fit`, `signaal_soort`, `signaal`, `signaal_datum`, `signaal_bron`, `directheid`, `grondslag`, `afgemeld_op`, `week`, `goedgekeurd_op`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `web_aanvraag` | `migraties/1225-webaanvraag.sql:6` | `id`, `bron`, `kv_sleutel`, `naam`, `organisatie`, `email`, `telefoon`, `pakket`, `bericht`, `taal`, `land`, `ontvangen`, `stand`, `stand_op`, `gemaakt` | alles (lezen, toevoegen, wijzigen, wissen) |
| `web_aanvraag_afgekeurd` | `migraties/1613-webaanvraag-afgekeurd.sql:5` | `kv_sleutel`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `deal_document_uniek` | `deal` | `migraties/1166-saleskansen.sql:34` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `001-basis.sql` | `migraties/001-basis.sql:1` |
| migratie `203-kantoor-lead.sql` | `migraties/203-kantoor-lead.sql:1` |
| migratie `504-opvolgen.sql` | `migraties/504-opvolgen.sql:1` |
| migratie `1065-acquisitie.sql` | `migraties/1065-acquisitie.sql:1` |
| migratie `1166-saleskansen.sql` | `migraties/1166-saleskansen.sql:1` |
| migratie `1225-webaanvraag.sql` | `migraties/1225-webaanvraag.sql:1` |
| migratie `1613-webaanvraag-afgekeurd.sql` | `migraties/1613-webaanvraag-afgekeurd.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
