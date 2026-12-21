# Harvest en overstap: koppelingen

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| `geheimen-en-koppelingen` | `leesGeheim` voor de sleutel; `sleutel-harvest.mjs` bewaart token en account-id na een controle bij Harvest (`npm run sleutel:harvest`) | `harvest.mjs:13`, `harvest.mjs:196`, `sleutel-harvest.mjs:1-27`, `package.json:9` |
| `facturen` | Uitgifte van een nummer op basis van `harvest_factuur` (HAR-13); `harvest()` in `maakFactuurRoutes`; `GET /api/facturenharvest` en `POST /api/harvestbetaling` lezen en schrijven het archief; `scripts/harvest-betaald.mjs` zet een Harvest-factuur in het portaal op betaald; `parseEur` uit `geld.mjs` | `facturen.mjs:520-524`, `server.mjs:927`, `facturen.mjs:63-80`, `facturen.mjs:277-288`, `scripts/harvest-betaald.mjs:1-5`, `harvest.mjs:14` |
| `orders-en-po` | `harvest()` in `maakOrderRoutes`; de PO-regel krijgt een eigen client met `maakHaal` en gebruikt `alles` | `server.mjs:941`, `server.mjs:1957-1958`, `po/po.mjs:23` |
| `offertes` | `maakSalesRoutes` krijgt `harvestHaal` voor de estimate-import (`uitEstimate`) | `server.mjs:923`, `sales.mjs:660`, `sales.mjs:663` |
| `prive` (Financiën) | `harvest()` in `maakFinancienRoutes` en in `kwartaalVoorBoard`; de inhoud is niet gelezen | `server.mjs:993`, `server.mjs:1002`, `server.mjs:1679` |
| `inkoop` | `inkoop/exact.mjs` leest `harvest_factuur` en `harvest_exact` | `migraties/1375-harvest-betaald-portaal.sql:34` |
| regels (DZT Regels) | `leesOrdersVoorRegels` krijgt `harvest()` | `server.mjs:2287` |
| `uren` | De import schrijft in `uur` en leest `uur_week`; het blok Overstap schrijft een tarief via `POST /api/tarieven` | `harvest.mjs:130`, `harvest.mjs:135`, `app.js:2552` |
| `klanten` | Het blok Overstap schrijft factuuradres en btw-nummer via `PUT /api/klanten/:id` | `app.js:2547`, `app.js:2549` |
| `command` | Het blok staat in `toonBeheer` in Instellingen › Accounts & bedrijf | `app.js:2851`, `app.js:2900`, `app.js:3127` |
| `care`, `ritten-en-reiskosten` | De overstapcheck leest `care_contract`, `rit_doorbelasting` en de instelling `bon_opslag` | `overstap.mjs:43`, `overstap.mjs:57` |
| `identiteit` | De overstapcheck leest `access_subject` en `google_subject` | `overstap.mjs:48` |
| `achtergrond-en-ai` | `elke` en de soort `regel` voor `harvest-facturen` | `server.mjs:1986`, `achtergrond.mjs:47` |
| `uitrol-en-bewaking` | `scripts/harvest-afkoppelen.mjs` staat in `scripts/`; `db.mjs` (`openDb`, `migreer`) | `scripts/harvest-afkoppelen.mjs`, `harvest.mjs:192` |
| `toetsen-en-poorten` | `toets.mjs` toetst de import, het archief en de overstapcheck | `toets.mjs:23` |

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Harvest API v2 (`api.harvestapp.com`) | GET-verzoeken met token en account-id op `/users`, `/clients`, `/tasks`, `/projects`, `/task_assignments`, `/time_entries`, `/invoices`; een vaste user-agent met een e-mailadres (niet overgenomen) | De lijsten in JSON, per pagina | `harvest.mjs:16`, `harvest.mjs:21-25`, `harvest.mjs:56-63`, `harvest.mjs:176` |
| Windows Taakplanner | Het afkoppelscript stopt en start de taak `DZT Uren` | | `scripts/harvest-afkoppelen.mjs:51-53` |

## Claude (MCP)

Geen MCP-tool van deze module gevonden.
