# Orders en PO: koppelingen

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De namen van modules komen uit [aanpak/indeling.md](../../../aanpak/indeling.md).

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| `offertes` (`sales.mjs`) | `totalen` voor het nettobedrag; de offerte zelf | `orders/orders.mjs:25`, `orders/orders.mjs:322` |
| `offertes` (`offertekit/pylib`) | PyMuPDF voor `pdftekst.py` | `po/pdftekst.py:14` |
| `facturen` (`facturen.mjs`, `factuur_pdf.mjs`) | De facturen bij een order; Ja en Nee op het factuurvoorstel (`GET /api/povoorstellen`, `POST /api/povoorstellen/:id/ja` en `/nee`); `maakPdf` voor de PDF van een inkooporder | `facturen.mjs:443-476`, `inkooporder/inkooporder.mjs:19` |
| `bank-en-amex` (`bank.mjs`) | `OPEN_CENT`: een volledig gecrediteerde factuur telt niet | `orders/orders.mjs:24`, `orders/orders.mjs:229` |
| `prive` (`financien/routes.mjs`) | Alleen de functie `vanHarvest` voor de vorm van een Harvest-factuur | `orders/orders.mjs:26`, `orders/orders.mjs:188` |
| `harvest-en-overstap` (`harvest.mjs`) | `harvestUitArchief` als Harvest-lezer van de server; `alles` voor de estimates | `server.mjs:1757`, `harvest.mjs:211`, `po/po.mjs:23` |
| `klanten` (de klantkaart) | De laatste mailgesprekken bij PO koppelen (`GET /api/klanten/:id/contact`) | `orders/scherm.js:39` |
| `service` (`werk/kern.mjs`, `werk/spiegel.mjs`, `werk/lezers.mjs`) | `blokkadesVan` (taak wacht); `WERK_VLAG`; `SERVICE_URL` voor de link van een inkoopregel uit `werkitem` | `orders/orders.mjs:29`, `inkooporder/inkooporder.mjs:20`, `klanten/inkoop.mjs:11`, `klanten/inkoop.mjs:130` |
| `projecten` (Werk) | + Taak via `POST /api/werkprojecten/:id/stappen` | `orders/scherm.js:65` |
| `project-documenten` (`werk/projectdoc-rapport.mjs`, `docmap/docmap.mjs`) | `documentHtml` en `esc` voor de PDF; `maakDocmap` en `vervang` voor de map in Drive | `inkooporder/inkooporder.mjs:22-23`, `inkooporder/inkooporder.mjs:106`, `inkooporder/inkooporder.mjs:190` |
| `mail-weging-en-concepten` (`mail/stil.mjs`, de conceptenlaag) | `werkdagenTussen` (ook in `klanten/inkoop.mjs` voor stil en nodig-op); concepten maken en bewaren | `orders/orders.mjs:27`, `klanten/inkoop.mjs:10`, `po/po.mjs:335-338`, `server.mjs:1959` |
| `mail-naar-werk` (`mail/notion-todo.mjs`) | `maakGesprekTodo` | `po/po.mjs:25`, `po/po.mjs:348` |
| `kantoor-motor` (`kantoor/leveranciers.mjs`) | `LEVERANCIERS` (namen, maildomeinen, merken, aanspreekpunt) | `orders/inkoopstatus.mjs:20`, `orders/inkooptaken.mjs:22`, `po/po.mjs:24` |
| `server` (`hulp.mjs`, `server.mjs`) | `audit`, `eis`, `mag`, `vlag`, `isDatum`, `isId`, `Fout`; de routes, sloten en de taak | `orders/orders.mjs:23`, `inkooporder/inkooporder.mjs:18` |
| `achtergrond-en-ai` | Het register `elke` voor de taak `po` | `server.mjs:1742-1743` |

`klanten/inkoop.mjs` hoort sinds het besluit van Losseny van 21 december 2026 bij deze module ([ORD-04](functionaliteiten/overzicht/ord-04-signalen-let-op.md)). `orders/orders.mjs:28` (`inkoopRegel`, `leesInkoopWerk`), `orders/inkoopstatus.mjs:19` en `inkooporder/inkooporder.mjs:21` (`orderTabel`) gebruiken het dus binnen de module. Wat het bestand van andere modules gebruikt, staat in de rijen `service` en `mail-weging-en-concepten` hierboven; verhuisd uit de [koppelingen van Klanten](../../klanten/klanten/koppelingen.md).

## Wat andere modules van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| `offertes` | `maakInkooptaken` bij akkoord; `leesEstimates`, `vanEstimate`, `pdfTekst` voor de import van een Harvest-estimate | `sales.mjs:30-31`, `sales.mjs:340-343`, `sales.mjs:607-612` |
| `offertes` (`sales/sales.js`) | Het scherm `window.dztOrders` op `/sales#orders`, zonder mailkeuze | `sales/sales.js:86-87` |
| `command` (`app.js`, `sw.js`) | Het scherm `window.dztOrders` als `#orders`; `/orders.js` in de cache | `app.js:2526-2528`, `sw.js:12` |
| `mail-kern` (`mail/routes.mjs`) | `bijBestelling` na Zet in Gmail | `mail/routes.mjs:23`, `mail/routes.mjs:873` |
| `mail-weging-en-concepten` (`mail/acties.mjs`) | `bijBevestiging` in de actieronde | `mail/acties.mjs:337-342` |
| `project-uitvoering` (`ontvangst/`, `licentie/`, `pakbon/`) | `isDigitaal`, `kaal`, `leverancierNamen`, `pastOp`; `SLEUTEL` en `MAX_PER_DAG`; `leesQuote` en `pdfTekst`; `inkoopArtikelen`; `orderTabel` uit `klanten/inkoop.mjs` | `ontvangst/ontvangst.mjs:17`, `ontvangst/ontvangst.mjs:20`, `licentie/licentie.mjs:23-25`, `licentie/licentie.mjs:397`, `pakbon/pakbon.mjs:21` |
| `inkoop` (`inkoop/`) | `pdfTekst` | `inkoop/inkoop.mjs:187`, `server.mjs:1974` |
| `regels-en-ketens` | `leesOrdersVoorRegels` voor `order_blokkade` | `server.mjs:2287`, `regels/kern.mjs:123-135` |
| `home` (`volgende/`, `sectie/`, `portaal/`) | `GET /api/orders` voor Volgende, een sectie en de regel Inkoop op Home | `volgende/volgende.mjs:41`, `sectie/sectie.mjs:108-113`, `portaal/portaal.js:129-131` |
| `kansen` (`salesapp/`) | `GET /api/orders` voor Hapert in Vandaag in Sales | `salesapp/salesapp.js:341-345` |
| `werk-scherm` (`werk/scherm.js`) | De knoppen PO's en PO maken naar `/inkooporder` | `werk/scherm.js:2210`, `werk/scherm.js:4257` |
| `klanten` (`klanten/routes.mjs`) | `leesInkoop`, `leesInkoopWerk` en `inkoopVan` uit `klanten/inkoop.mjs` voor het blok Inkoop op het klantprofiel (KLA-07) | `klanten/routes.mjs:26`, `klanten/routes.mjs:298`, `klanten/routes.mjs:322`, `klanten/routes.mjs:330` |
| `assistent-en-gesprek` (`scherm/routes.mjs`, het scherm-kanaal) | `inkoopOrde` uit `klanten/inkoop.mjs` | `scherm/routes.mjs:22`, `scherm/routes.mjs:135` |
| `schil` (`dzt-schil.js`) | Het menu-item Orders; `dztKleur` voor de kleur van een signaal | `dzt-schil.js:673`, `orders/scherm.js:135` |

## Getoonde schermen van andere modules

Het scherm Orders linkt naar de offerte (`#offerte/<id>`, module `offertes`), de factuur (`#factuur/<id>`, module `facturen`), het mailgesprek (`#gesprek/<id>`, alleen in Command) en het project (`/werk#project/<id>`, module `projecten`) (`orders/scherm.js:108`, `orders/scherm.js:78`, `orders/scherm.js:110`, `orders/scherm.js:114`).

## Extern

| Dienst | Wat gaat erheen of komt terug | Vindplaats |
|---|---|---|
| Gmail (van de eigenaar) | PO-mails en hun PDF lezen; quotes zoeken en lezen; verzonden mail zoeken voor de aanvrager. Alleen lezen | `po/po.mjs:242-243`, `po/po.mjs:268`, `po/po.mjs:314` |
| Harvest API v2 `/estimates` | Alleen lezen | `po/po.mjs:121` |
| Notion (Kleine to-do's) | Een todo per PO | `po/po.mjs:348` |
| Linear GraphQL API | Alleen lezen, alleen voor het klantprofiel (KLA-07): de issues met een label uit de groep `orderstatus`, met de sleutel uit het geheim `linear-lezen`. Verhuisd uit de [koppelingen van Klanten](../../klanten/klanten/koppelingen.md) | `klanten/inkoop.mjs:59-72`, `server.mjs:598`, `server.mjs:1716` |
| Google Drive | PDF van een inkooporder uploaden, submap zoeken of maken, naam wijzigen bij intrekken | `inkooporder/inkooporder.mjs:100-116`, `inkooporder/inkooporder.mjs:219-220` |

## Claude (MCP)

| Tool | Waar | Vindplaats |
|---|---|---|
| `orders_lezen`, `order_po_koppelen` | Alleen de lokale stdio-MCP van de eigenaar (module `assistent-en-gesprek`) | `mcp-tools.mjs:57`, `mcp-tools.mjs:340-370`, `mcp.mjs:274` |
| `po_maken`, `po_lezen` | De teamkoppeling (module `uren-mcp`) | `urenmcp/mcp.mjs:890-910`, `urenmcp/mcp.mjs:1216-1229` |
