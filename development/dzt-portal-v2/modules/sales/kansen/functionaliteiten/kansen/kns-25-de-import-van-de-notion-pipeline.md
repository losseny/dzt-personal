# KNS-25 De import van de Notion-Pipeline

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script leest de Pipeline en de Opvolg-acties uit Notion en zet ze als kansen, dossiers en vervolgacties in de database. Standaard een proefrun die alleen rekent en een rapport geeft.
- **Stand in v1:** aan als script; geen route en geen achtergrondtaak (`package.json:179`). `[gecontroleerd]`.
- **Wie:** wie op de server `npm run sales:import` kan draaien; de database als eigenaar (`scripts/sales-import.mjs:26`); de Notion-leessleutel `notion-lezen` (`scripts/sales-import.mjs:15-16`).
- **Schermen:** geen scherm; uitvoer in PowerShell en zo nodig een rapportbestand (`scripts/sales-import.mjs:29-41`).
- **Routes, functie of taak:** `npm run sales:import` en `-- --echt` en `-- --rapport <pad>` (`scripts/sales-import.mjs:1-43`); `leesPipeline`, `leesActies`, `leesBlokken`, `importeer` (`salesdb/import.mjs:27-148`); vertaling `naarRij`, `klantVan`, `dossierUit`, `naarActie`, `besluit` (`salesdb/kern.mjs:24-134`).
- **Regels:** leest alleen Notion, schrijft er nooit naar (`salesdb/import.mjs:2`). Hooguit 50 pagina's van 100 per lijst, anders fout `notion_te_groot` (`salesdb/import.mjs:15-25`); de inhoud van een pagina tot twee lagen diep (`salesdb/import.mjs:31-42`). Bij een verbroken verbinding nog twee pogingen (`scripts/sales-import.mjs:20`). Matchen op `notion_id` en `attio_id`, nooit op naam (`salesdb/kern.mjs:3`). De klant komt uit de Notion-relatie via `externe_ref`; twee klanten met "Loopt via" worden eindklant en partner; anders blijft de kans erin met een reden in `twijfel` (`salesdb/kern.mjs:24-36`). Een pagina zonder naam of met een onbekende status, of een botsend Attio-id of documentnummer, komt niet over en staat in het rapport (`salesdb/kern.mjs:88-89`, `salesdb/import.mjs:82-90`). Besluit per rij: nieuw, `dzt_wint` (bewerkt in DZT, niets wijzigen), `niet_nieuwer` of bijwerken (`salesdb/kern.mjs:129-134`). De kopjes van de pagina gaan naar de vijf dossiervelden, de rest naar `wat_speelt`, Attio naar `brongegevens` (`salesdb/kern.mjs:39-80`). Waarde in centen, null blijft null (`salesdb/kern.mjs:9`). Open Opvolg-acties met één kans worden `deal_actie` met de Notion-pagina als id; anders de oude invoer "Volgende actie" (`salesdb/kern.mjs:119-126`, `salesdb/import.mjs:124-135`). Daarna koppelt de import offertes aan de kans op `notion_deal_id` en zet `deal_opvolging` om naar het interne id (`salesdb/import.mjs:137-139`). Alles in één transactie; bij een fout terug (`salesdb/import.mjs:105-147`). Het rapport noemt alleen namen van twijfelgevallen, geen adressen of bedragen per kans (`salesdb/import.mjs:62`).
- **Gegevens:** schrijft `deal`, `deal_historie`, `deal_actie`, `offerte` (`deal_id`), `deal_opvolging`; leest `externe_ref`, `klant`, `gebruiker`.
- **Toets:** `salesdb/toets.mjs:7` (kern), `salesdb/toets.mjs:70` (database: proefrun, idempotent, DZT wint, terugdraaien, unieke sleutels), `salesdb/toets-kansen.mjs:129` (D).
- **Zekerheid:** `[gecontroleerd]`. Of en wanneer de import in productie draaide is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importeer`, `stand`, `leesBlokken` | `salesdb/import.mjs:64`, `salesdb/import.mjs:50`, `salesdb/import.mjs:31` |
| `naarRij`, `klantVan`, `dossierUit`, `naarActie`, `besluit` | `salesdb/kern.mjs:86`, `salesdb/kern.mjs:24`, `salesdb/kern.mjs:52`, `salesdb/kern.mjs:119`, `salesdb/kern.mjs:129` |
| Het script | `scripts/sales-import.mjs:13` |
