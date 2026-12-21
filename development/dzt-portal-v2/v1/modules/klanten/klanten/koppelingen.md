# Klanten: koppelingen

**Module:** [Klanten](klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

Wat deze module van andere gebruikt:

- **Geheimen en koppelingen** (`koppeling.mjs`): `leesNotionBron` en `NOTION_BRONNEN`; met `crm.postgres` aan vraagt `leesNotionBron` de pagina's aan `klanten/crm-db.mjs` (`klanten/routes.mjs:17`, `klanten/kern.mjs:9`, `koppeling.mjs:14`, `koppeling.mjs:44`).
- **Projecten** (`werk/projecten.mjs`, `werk/dubbel.mjs`): `projectStanden` voor de stand per locatie (`klanten/routes.mjs:29`, `klanten/team.mjs:20`); `voegKlantenSamen` voor samenvoegen (`klanten/routes.mjs:23`); `geenDubbel` voor een project uit Nieuwe klant? (`klanten/nieuw.mjs:18`).
- **Service** (`werk/kern.mjs`, `werk/escalatie.mjs`, `werk/spiegel.mjs`, `werk/lezers.mjs`): `CARE_SQL`, `GEEN_CONTRACT_SQL`, `DICHT_SQL`, `TEAM`, `amsterdam`, `volgendeVervaldag` (`klanten/routes.mjs:30`, `klanten/team.mjs:23`, `klanten/reis.mjs:7`); `GRENS`, `KORT_SQL`, `werkMinuten` voor de vorm (`klanten/team.mjs:22`); de flags `werk` en `werk.schrijver` (`klanten/routes.mjs:33`, `klanten/team.mjs:21`).
- **Uren** (`uren.mjs`): `agendaSuggesties` om privé en afgezegde afspraken weg te laten (`klanten/routes.mjs:20`).
- **Offertes** (`sales.mjs`): `totalen` voor de netto-som op het profiel (`klanten/routes.mjs:21`). **Kansen** (`salesdb/kansen.mjs`, `opvolgen/kern.mjs`): `leesKansen` en `PIPELINE_BRON` (`klanten/routes.mjs:31`, `klanten/kern.mjs:10`).
- **Klantportaal** (`klantportaal/routes.mjs`): `SCHERM` en `webHtml` voor de webpagina van een rapport (`klanten/team.mjs:18`).
- **Facturen** (`factuur_pdf.mjs`): `maakPdf` voor de nieuwe PDF na bewerken (`klanten/team.mjs:17`).
- **Mail** (`mail/koppelregel.mjs`, `mail/acties.mjs`, `mail/stil.mjs`): `klantSleutels` en `lijktPrive` (`klanten/nieuw.mjs:14-15`).
- **Orders en PO** (`klanten/inkoop.mjs`; het bestand hoort sinds het besluit van Losseny van 21 december 2026 bij die module): `leesInkoop`, `leesInkoopWerk` en `inkoopVan` voor het blok Inkoop op het profiel (KLA-07) (`klanten/routes.mjs:26`, `klanten/routes.mjs:298`, `klanten/routes.mjs:322`, `klanten/routes.mjs:330`). Wat het bestand zelf gebruikt (`werkdagenTussen`, `SERVICE_URL`, Linear), staat in de [koppelingen van orders-en-po](../../sales/orders-en-po/koppelingen.md) en in [ORD-04](../../sales/orders-en-po/functionaliteiten/overzicht/ord-04-signalen-let-op.md).
- **Kantoor-motor** (`kantoor/leveranciers.mjs`): `LEVERANCIERS` voor Nieuwe klant? (`klanten/nieuw.mjs:13`).
- **Server** (`hulp.mjs`, `db.mjs`): `audit`, `eis`, `mag`, `vlag`, `isId`, `isDatum`, `tekst`, `openDb` (`klanten/routes.mjs:22`, `klanten/documenten.mjs:13`, `klanten/crm-db.mjs:13`, `klanten/crm-db.mjs:128`).
- **Offertes** (`offertekit/assets/`): de lettertypen voor de PDF van een bewerkt rapport (`klanten/team.mjs:33`, `klanten/team.mjs:39`).

Wat andere modules van deze gebruiken:

- **Mail**: `importKoppeling` voor de klant van een rapport-bijlage (`server.mjs:466`), `pdfNaam` (`mail/routes.mjs:22`); de koppelregel gebruikt `klanten/kern.mjs` en `klanten/crm-db.mjs` (`mail/koppelregel.mjs:6`, `mail/koppelregel.mjs:8`).
- **Offertes en de offerte uit mail**: `importKoppeling` (`server.mjs:923`, `server.mjs:1690`); `sales.mjs` gebruikt `klanten/kern.mjs` (`sales.mjs:28`).
- **Service en Projecten**: `importKoppeling` (`server.mjs:1049`); de recente mail van een klant voor Vul aan met AI (`server.mjs:1051`); `klanten/kern.mjs` in `werk/support.mjs:22` en `werk/spiegel.mjs:11`; `magZichtSql` en `SOORTEN` in `werk/projecten.mjs:27`; het vak Reports bij een project opent rapporten via KLA-24 (`werk/scherm.js:3638`).
- **Orders en PO**: de laatste mailgesprekken van een klant bij PO koppelen (`GET /api/klanten/:id/contact`, `orders/scherm.js:39`). `klanten/inkoop.mjs` staat hier niet meer: het hoort sinds 21 december 2026 bij orders-en-po; wie het gebruikt, staat in de [koppelingen van orders-en-po](../../sales/orders-en-po/koppelingen.md).
- **Opvolgen**: `laatsteMail` (`server.mjs:592`); het scherm Opvolgen leest `GET /api/klanten` (`app.js:8566-8568`).
- **Kansen (bord van Sales)**: `notionData` voor de namen (`klanten/routes.mjs:237`, `server.mjs:597`).
- **Uren en Vandaag en dag**: de klant per afspraak (KLA-39, `server.mjs:596`, `server.mjs:633`).
- **Zoeken en inbox**: `klanten/documenten.mjs` voor vertrouwelijke rapporten (`zoek/zoek.mjs:26`); de zoekresultaten tonen het logo via KLA-30 (`dzt-schil.js:1098`).
- **Notities**: `GET /api/klanten/:id/dossier` (`notities.mjs:186`) is een route van Notities onder het pad `/api/klanten`; het blok Klantdossier op het profiel leest hem (`app.js:9040`).
- **Beveiliging**: de securitybot mailt aan contactpersonen met technisch contact (KLA-15); niet gelezen.
- **Home**: Nieuwe klant? staat op `/portaal#feedback` (`portaal/portaal.js:1582`, `portaal/portaal.js:1696-1737`) met een teller op Home (`portaal/portaal.js:267`).

Schermen van andere modules op de klantkaarten:

- Command `#klant/<id>`: Voorbereiden en + Notitie (Notities, `app.js:9142`), Klantdossier en Todo's uit notities (Notities, `app.js:9036-9048`), Care-reis en Care-rapporten (Care, `app.js:9012-9035`), Mijn DZT (Klantportaal, `app.js:9156`, `app.js:9165`), Nieuwe klus (Service, `app.js:8972-8988`), + Project (Projecten, `app.js:9152`), het koppelen via `POST /api/koppelingen` (Geheimen en koppelingen, `app.js:8904`).
- Portaal `/werk#klant/<id>`: Kansen (`/api/kansen`, Kansen, `werk/scherm.js:721-733`), Ticket maken, toewijzen en sluiten (Service, `werk/scherm.js:812-838`), Open documentatie (Project-documenten, `werk/scherm.js:791`), het mailblok voor de eigenaar (Mail, `werk/scherm.js:920`).

## Extern

- **Notion**: lezen met de leessleutel zolang `crm.postgres` uit staat (`klanten/routes.mjs:2`, `klanten/routes.mjs:55-57`); er wordt niet naar Notion geschreven (`klanten/routes.mjs:3`).
- **Linear**: niet vanuit deze module zelf. De server geeft het object `linear` mee aan `maakKlantRoutes` (`server.mjs:598`) en het profiel geeft het door aan `leesInkoop` (`klanten/routes.mjs:298`). Die functie staat in `klanten/inkoop.mjs` van orders-en-po (zie de [koppelingen van orders-en-po](../../sales/orders-en-po/koppelingen.md)).
- **Websites van klanten**: het logo, via https met de eigen lookup die interne adressen weigert (`klanten/logo.mjs:48`).
- **Google Agenda**: de agenda van de eigenaar via `agenda` (`klanten/routes.mjs:441`, `server.mjs:597`); de koppeling zelf staat in de module Vandaag en dag.
- **DZT Mail**: de eigen mailtabellen, geen verbinding naar buiten vanuit deze module.

## Claude (MCP)

- De lokale koppeling (`mcp-tools.mjs`, `mcp.mjs`, module Assistent en gesprek): `klant_lezen` (`GET /api/klanten` en `GET /api/klanten/:id`, `mcp-tools.mjs:220-235`), `klant_feiten` (`GET /api/werkklant/:id/feiten`, `mcp-tools.mjs:237-255`), `klant_bijwerken` (`POST /api/klanten/:id/profiel`, `mcp-tools.mjs:257-266`), `contact_opslaan` (`POST /api/klanten/:id/contact`, `mcp-tools.mjs:268-274`), `rapport_opslaan` (`POST /api/documenten`, `mcp.mjs:216-247`).
- De teamkoppeling (`urenmcp/mcp.mjs`, module Uren-MCP, groep `klanten`): `klanten_lijst` (`GET /api/werkklanten`), `klant_feiten` (`GET /api/werkklant/:id/feiten`), `klant_kaart` (`GET /api/werkklant/:id`), `klant_aanmaken` (`POST /api/klanten`, alleen met `beheer.stamdata`) (`urenmcp/mcp.mjs:1395-1418`, `urenmcp/mcp.mjs:429-464`).
