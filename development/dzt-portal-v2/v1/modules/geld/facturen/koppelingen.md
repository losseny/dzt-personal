# Facturen: koppelingen

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| Uren | Goedgekeurde, vergrendelde uurregels met verkooptarief en kwalificatie | `facturen.mjs:168-181` |
| Ritten | `openRitten` en `kmBedrag`: goedgekeurde ritten met km-tarief | `facturen.mjs:16`, `ritten.mjs:51`, `ritten.mjs:60` |
| Declaraties | `openBonnen`, `bonOpslag`, `doorbelastBedrag`: bonnen op het project met opslag | `facturen.mjs:17`, `declaraties.mjs:39-47` |
| Bank en Amex | `OPEN_CENT`: het open bedrag van een factuur met creditnota's | `facturen.mjs:18`, `bank.mjs:128` |
| Offertes | `maakTermijnFacturen` maakt de termijnfacturen uit een offerte | `facturen.mjs:19`, `facturen.mjs:338`, `termijnen.mjs:72` |
| Financiën | `vanHarvest`: een Harvest-factuur omzetten | `facturen.mjs:20`, `financien/routes.mjs:27` |
| Mail (kern) | `volgConcept` voor de mailcontrole; `gmail.concept`, `gmail.conceptBestaat`, `gmail.gekoppeld` voor de mailconcepten | `facturen.mjs:15`, `gmail.mjs:280`, `facturen.mjs:613-625` |
| Mail (weging en concepten) | Versturen vanaf de factuur gaat via `GET /api/v1/concepten` en `POST /api/v1/concepten/:id/verstuur` | `sales/schermen.js:2104`, `sales/schermen.js:2116` |
| Harvest-import | Het archief `harvest_factuur` en de lezer `harvestUitArchief` | `server.mjs:1757`, `harvest.mjs:211` |
| Orders en PO | Het factuurvoorstel in `po_order.voorstel` | `facturen.mjs:445-476`, `po/po.mjs:298` |
| Gedeeld (`hulp.mjs`) | `eis`, `isDatum`, `isEmail`, `isEmails`, `isId`, `tekst`, `mag`, `audit` | `facturen.mjs:12` |
| Back-up | `planFactuurBackup` na uitgeven | `server.mjs:1765`, `backup.mjs:239` |
| Offertes (offertekit) | Poppins en het logo uit `offertekit/assets` voor de PDF | `factuur_pdf.mjs:18-21` |

## Wat andere modules van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| Care | `BTW_BP`, `UREN_VANAF`, `bedragVan`; Care-regels op een factuur | `care.mjs:12`, `care/rapport.mjs:24` |
| Offertes | `BTW_BP` in `termijnen.mjs`; de knop Factuur maken op een offerte | `termijnen.mjs:12`, `sales/schermen.js:916-919` |
| Claude-koppeling (`urenmcp/`) | `DUBBEL_CONCEPT`, `INVULVELD`, `BTW_TWIJFEL`, `totalen`; de routes `POST /api/facturen`, `GET /api/facturen/:id`, `GET /api/facturen` intern | `urenmcp/mcp.mjs:57`, `urenmcp/mcp.mjs:612-653` |
| Kantoor | `conceptFacturen`, `openstaandeFacturen` | `kantoor/bronnen.mjs:16`, `kantoor/bronnen.mjs:318-319` |
| Vandaag (ochtendbriefing) | `urenNietGoedgekeurd`; de routes `GET /api/facturen` en `GET /api/factureerbaar` | `server.mjs:632`, `vandaag/open.mjs:545` |
| Sectie (eigenaar) | `GET /api/facturen` en `GET /api/facturenharvest?alle=1` | `sectie/sectie.mjs:134-135` |
| Bank en Amex | Het scherm Geld leest `GET /api/facturen`, `GET /api/facturenharvest`, `GET /api/factureerbaar`, `GET /api/povoorstellen` | `sales/schermen.js:1045-1072` |
| Inkoop | `verkoopRonde` leest uitgegeven facturen met PDF en schrijft `factuur_exact` | `inkoop/exact.mjs:193-217` |
| Klanten | `GET /api/lijsten` geeft factuurgegevens van klanten aan wie `factuur.lezen` heeft; `PUT /api/klanten/:id` schrijft dezelfde factuurvelden als FAC-12 | `server.mjs:529`, `server.mjs:547`, `server.mjs:843-873` |
| Script | `harvestBetaling` in `scripts/harvest-betaald.mjs` | `scripts/harvest-betaald.mjs:5` |
| Veel modules met een PDF | `maakPdf`, `ASSETS`, `POPPINS` uit `factuur_pdf.mjs`: Klantportaal, Inkooporder, Pakbon, Care-rapport, Verslag, Learning, Huisstijl, Werk, Klanten, Payroll, Voortgang, Oplevering en `server.mjs` | `server.mjs:199`, `klantportaal/routes.mjs:25`, `inkooporder/inkooporder.mjs:19`, `pakbon/pakbon.mjs:19`, `care/rapport.mjs:23`, `verslag/webversie.mjs:9`, `verslag/verslag.mjs:23`, `learning/routes.mjs:21`, `learning/stage.mjs:16`, `huisstijl/routes.mjs:20`, `werk/projectnotitie.mjs:11`, `werk/meetingrapport.mjs:4`, `werk/projectdoc.mjs:12`, `werk/engineering.mjs:11`, `werk/projectdoc-rapport.mjs:9`, `klanten/team.mjs:17`, `payroll/payroll.mjs:20`, `voortgang/routes.mjs:16`, `oplevering/oplevering.mjs:27` |
| Veel modules met geld | `geld.mjs`: Offertes (`sales.mjs`), Harvest-import, Offertes (termijnen), Vandaag, Financiën, Payroll, Declaraties | `sales.mjs:20`, `harvest.mjs:14`, `termijnen.mjs:11`, `vandaag/open.mjs:19`, `financien/kern.mjs:14`, `financien/routes.mjs:17`, `payroll/payroll.mjs:21`, `declaraties/bundel.mjs:20` |

## Schermen van deze module in bestanden van een andere module

De schermen Facturen en Factuur staan in `sales/schermen.js` (module Offertes volgens de indeling): `sales/schermen.js:1251-1562` (overzicht), `sales/schermen.js:1893-2037` (vrije factuur, factuur, annuleren, credit) en `sales/schermen.js:2065-2177` (klantgegevens, versturen, mailvensters). De mailkaart en `conceptVenster` deelt het met offertes (`sales/schermen.js:2039-2063`, `sales/schermen.js:2180`). De schil op het portaal is `sales/sales.js` (`sales/sales.js:148`, `sales/sales.js:155`); het menu van het portaal in `dzt-schil.js` (`dzt-schil.js:673`, `dzt-schil.js:695`); in Command `app.js:368` en `app.js:559`. De bedrijfsgegevens staan in `app.js:2569-2586` (Instellingen).

Het scherm van deze module toont ook de Care-sectie van de module Care in de tab Te factureren (`sales/schermen.js:1547`, `sales/schermen.js:1830`).

## Extern

| Dienst | Wat gaat erheen en terug | Vindplaats |
|---|---|---|
| Gmail (van de gebruiker zelf) | Een mailconcept met de PDF als bijlage; terug het id van het concept. De controle leest Verzonden | `facturen.mjs:625`, `facturen.mjs:639`, `facturen.mjs:147-162` |
| `mail.google.com` | Links naar de concepten in het antwoord en op het scherm | `facturen.mjs:629`, `facturen.mjs:641`, `sales/schermen.js:2052` |
| Google Chrome (lokaal) | De HTML gaat naar Chrome zonder venster; terug een PDF | `factuur_pdf.mjs:131-150` |
| Exact | Geen koppeling in deze module; alleen de handmatige stand (FAC-19) en de CSV (FAC-26). De verzending naar het verkoopadres doet de module Inkoop | `facturen.mjs:578`, `facturen.mjs:649` |

## Claude (MCP)

De tools staan in `urenmcp/mcp.mjs` (module Claude-koppeling), achter de vlag `mcp.factuur`, alleen voor de eigenaar:

| Tool | Wat | Vindplaats |
|---|---|---|
| `factuur_concept_maken` | Een concept met 1 tot 30 vrije regels via `POST /api/facturen` (zonder uren), hooguit 10 per dag, met de waarschuwingen terug | `urenmcp/mcp.mjs:612-637`, `urenmcp/mcp.mjs:1464`, `urenmcp/mcp.mjs:84` |
| `factuur_proforma` | De link naar de pro forma van een concept | `urenmcp/mcp.mjs:639-646`, `urenmcp/mcp.mjs:1471` |
| `facturen_lezen` | De concepten (hooguit 50) met de waarschuwingen | `urenmcp/mcp.mjs:647-653` |
