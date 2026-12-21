# Project-uitvoering: koppelingen

**Module:** [Project-uitvoering](project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module gebruikt of toont | Vindplaats |
|---|---|---|
| Projecten | De projectpagina toont de knoppen Oplevering en Pakbon, de vakken Voortgang en Scope en de kaart Licenties; `GET /api/werkprojecten/:id` geeft `oplevering` en `licenties` | `werk/scherm.js:2208-2209`, `werk/scherm.js:2225`, `werk/scherm.js:2247`, `werk/projecten.mjs:421-422`, `werk/projecten.mjs:443` |
| Projecten (projectlog) | De oplevering leest regels met `in_rapport`; het vinkje zet je in het log | `oplevering/oplevering.mjs:222`, `oplevering/scherm.js:192` |
| Projecten (rekenkern) | `naamWoorden` uit `werk/projectauto.mjs` voor de koppeling op naam | `licentie/licentie.mjs:26` |
| Project-documenten | `werk/projectdoc-rapport.mjs` (`documentHtml`, `badge`, `esc`, `tellers`, `installatieDeel`, `apparatenSub`, `rapportHtml`) voor alle PDF's; `installatieVan` uit `werk/projectdoc.mjs`; de plekken (`projectdoc_punt`) als items van Voortgang; `projectdoc` en `projectdoc_software` voor SLC en XProtect; de knop Rapport (PDF) in Documentatie roept `GET /api/projectdocrapport/:id` aan (PDO-40) | `oplevering/oplevering.mjs:30-31`, `voortgang/voortgang.mjs:10`, `pakbon/pakbon.mjs:23`, `voortgang/routes.mjs:43`, `licentie/licentie.mjs:119`, `licentie/licentie.mjs:337`, `werk/scherm.js:2382` |
| Werk-scherm | De vakken in de schil (WSC-30); `WERK_VLAG` uit `werk/spiegel.mjs`; de pagina's op `support.` en `projecten.` | `werk/spiegel.mjs:19`, `server.mjs:250-251` |
| Werk (engineering) | `leesXlsx` uit `werk/engineering.mjs` voor de sheet en de mastersheet | `voortgang/routes.mjs:19`, `scope/scope.mjs:14` |
| Werk (partner) | `isPartnerVan` voor het installatierapport | `oplevering/oplevering.mjs:29`, `oplevering/oplevering.mjs:323` |
| Service | De Care-melding in de supportintake en de Linear-brug; de merker `care_melding` in de intake | `werk/support.mjs:29`, `werk/support.mjs:181`, `werk/support.mjs:216`, `werk/spiegel.mjs:16`, `werk/spiegel.mjs:300-301`, `werk/scherm.js:567` |
| Service (escalatie) | `relayMail` voor de afloopmail | `licentie/licentie.mjs:22` |
| Orders en inkoop | `inkoopArtikelen` voor het pakbonvoorstel; `isDigitaal`, `kaal`, `leverancierNamen`, `pastOp`, `SLEUTEL`, `MAX_PER_DAG` uit `orders/inkoopstatus.mjs`; `orderTabel` uit `klanten/inkoop.mjs`; de orderstatus van `projectstap`; Ongedaan in Orders | `pakbon/pakbon.mjs:21`, `ontvangst/ontvangst.mjs:17`, `ontvangst/ontvangst.mjs:20`, `licentie/licentie.mjs:25` |
| PO | `leesQuote` en `pdfTekst` uit `po/po.mjs` | `licentie/licentie.mjs:23`, `server.mjs:2381` |
| Kantoor | `LEVERANCIERS` uit `kantoor/leveranciers.mjs` | `ontvangst/ontvangst.mjs:18` |
| Mail | `maakConcepten`, `metTransactie` voor de mailvoorstellen; de mailacties roepen `bijVerzendmail` aan; `voortgang/routes.mjs` levert `contactenVan` en `mailboxVan` ook aan `beveiliging/melding.mjs` | `voortgang/routes.mjs:17-18`, `oplevering/oplevering.mjs:21-23`, `mail/acties.mjs:345-347`, `beveiliging/melding.mjs:21` |
| Klantportaal (Mijn DZT) | Leest `rijenVan`, `samenvatting` en `opleveringVoorKlant`; `maakMail` en `PORTAAL` uit `klantportaal/klantmail.mjs` voor de akkoordmail; de akkoordpagina staat op het adres van Mijn DZT | `klantportaal/routes.mjs:22`, `klantportaal/routes.mjs:26-27`, `klantportaal/routes.mjs:365-370`, `oplevering/akkoord.mjs:21`, `server.mjs:1376` |
| Regels (DZT Regels, Open) | `pakbon_getekend` en `licentie_verloopt` lezen pakbonnen en `leesBijnaVerlopen`; `drempelVan` uit `regels/kern.mjs` | `regels/kern.mjs:87-92`, `regels/kern.mjs:111-122`, `regels/routes.mjs:14`, `licentie/licentie.mjs:24` |
| Sales | De tab Licenties op `/sales` | `sales/sales.js:102-147`, `sales/sales.js:155` |
| Portaal-Home | Tegel en teller Onderweg | `portaal/portaal.js:268`, `portaal/portaal.js:328`, `portaal/portaal.js:779` |
| Inbox | Het belletje opent `/onderweg` en `/sales` | `inbox/inbox.js:124` |
| Push | `stuurPush` en `stilUur` uit `push.mjs` | `server.mjs:69`, `server.mjs:2104` |
| Factuur-PDF | `maakPdf` uit `factuur_pdf.mjs` (Chrome) voor alle PDF's | `voortgang/routes.mjs:16`, `oplevering/oplevering.mjs:27`, `pakbon/pakbon.mjs:19` |
| Platform | `audit`, `eis`, `mag`, `vlag`, `isId`, `isDatum`, `tekst` uit `hulp.mjs`; `openDb` uit `db.mjs` | `voortgang/routes.mjs:15`, `scope/scope.mjs:188` |
| Uitrol en bewaking | `scripts/oplevering.mjs` en `scripts/licentie-import.mjs` staan in `scripts/` | `package.json:63` |

## Extern

| Dienst | Wat erheen en terug gaat | Vindplaats |
|---|---|---|
| Google Drive API | Export van een sheet als xlsx met de sleutel `google-drive-lezen`; alleen lezen | `voortgang/routes.mjs:23`, `voortgang/routes.mjs:31`, `voortgang/routes.mjs:67` |
| Gmail (van de eigenaar) | Zoeken naar Care Plus Agreement en Reseller Quote, de PDF-delen lezen | `licentie/licentie.mjs:208-229`, `licentie/licentie.mjs:237` |
| Workspace-relay | De mails van het online akkoord en de afloopmail | `server.mjs:485`, `licentie/licentie.mjs:326` |
| Chrome (via `maakPdf`) | HTML naar PDF | `factuur_pdf.mjs` (niet gelezen) |
| Web Push | De push bij Binnen | `ontvangst/ontvangst.mjs:245` |

## Claude (MCP)

Geen MCP-tool van deze module gevonden in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md).
