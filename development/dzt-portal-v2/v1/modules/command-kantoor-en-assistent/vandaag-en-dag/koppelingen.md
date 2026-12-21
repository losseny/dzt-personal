# Vandaag en dag: koppelingen

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module gebruikt of levert | Vindplaats |
|---|---|---|
| command | Het startscherm `#vandaag`, de momentkaart, de autostand en Instellingen tekenen in `app.js` wat de functies van `jedag.js` (deze module, sinds 21 december 2026) uitrekenen; Command laadt en serveert `jedag.js` (`index.html:1877`, `server.mjs:1196`, `sw.js:12`). Ze lezen `/api/open`, `/api/moment`, `/api/dag`, `/api/reis`, `/api/denktank`, `/api/onderweg`, `/api/afstand`, `/api/naarhuis`, `/api/tegel`, `/api/meeting`, `/api/voorbereiding`, `/api/routesteller` | `app.js:6978`, `app.js:7057`, `app.js:7115`, `app.js:7136`, `app.js:7168`, `app.js:7297`, `app.js:7303`, `app.js:7423`, `app.js:3153` |
| kantoor-motor, assistent-en-gesprek (via `jedag.js`) | De microfoon van het Kantoor gebruikt `jeDag.spraakCorrigeer` en `spraakTermen` (VND-67); de ochtendkaart in het gesprek `jeDag.blok` (VND-60); het gesprek onder het startscherm `jeDag.nietNu` en `zaakVan` (VND-61); het scherm-kanaal toont de momentkaart met `jeDag.opening` (VND-62) | `app.js:9978-9990`, `app.js:10009`, `app.js:10120`, `app.js:6683-6688`, `app.js:4017` |
| schil-en-home | De Home van het portaal leest `/api/open?stil&kort=1`, `/api/overzicht`, `/api/meetingvoorbereiding`, `/api/klaargezet`, `/api/todo`; vegen gaan naar `POST /api/open` en `POST /api/todo`; het icoon in de schil opent `/tekst` | `portaal/portaal.js:134`, `portaal/portaal.js:149`, `portaal/portaal.js:265`, `portaal/portaal.js:269`, `portaal/portaal.js:1103-1129`, `dzt-schil.js:1007-1013` |
| kantoor-motor | De opener van het Kantoor maakt Je dag (`jeDag`) en levert Je wacht op aan Open; het Kantoor leest Open (`rijVan`, `rijen`), `GET /api/meeting` en de lezers `werkblok`, `chief` en `genoemd`; acties op tickets gaan als voorstel naar `POST /api/kantoor`; `vraagClaudeCli` en `vraagClaudeOnderzoek` | `server.mjs:602-604`, `server.mjs:633-635`, `vandaag/open.mjs:529`, `vandaag/open.mjs:428-430`, `dag/routes.mjs:688-691` |
| assistent-en-gesprek | De MCP-tools `open_lezen`, `dashboard_lezen`, `dag_lezen`, `todo_maken`, `todo_lezen`, `todo_ongedaan`, `todo_status` | `mcp-tools.mjs:90-120`, `mcp-tools.mjs:192-315` |
| uren-en-reizen (uren, ritten, urenapp, urenmcp) | Open leest `/api/weken`, `/api/agenda`, `/api/ritten`, `/api/urenvoorstel`; `PRIVE`, `REIS`, `fysiekePlek`, `agendaSuggesties` uit `uren.mjs`; het vertrekadres en `echteRoute` uit `vertrekadres.mjs`; de Team-MCP biedt `dashboard_lezen`, `takenlijst_lezen` en `takenlijst_afvinken`; `uren.mjs` gebruikt `agenda.mjs` voor de koppeling | `vandaag/open.mjs:11`, `vandaag/open.mjs:526-541`, `dag/routes.mjs:18`, `urenmcp/mcp.mjs:1121-1135`, `agenda.mjs:89-93` |
| mail (DZT Mail) | Werklijst, inbox, concepten, de weging, `isAutomaat`, `feestdag`, `planblok`, `wachtLijst`, `priveGesprekken`; concepten via `mailRoep`; potlood en vrije momenten uit `agenda.mjs` | `vandaag/open.mjs:17-18`, `vandaag/doorzet.mjs:75-93`, `dag/routes.mjs:36-38`, `dag/routes.mjs:1162-1169`, `server.mjs:1723`, `mail/concepten-ai.mjs:50` |
| werk | `maakTicket`, `SCHRIJVER_VLAG`, `meldingUit`, de lezers van Service, de radar, `GET /api/mijnwerk`, `PUT /api/werk/:id`, `PUT /api/projectstappen/:id`, projectfases | `vandaag/doorzet.mjs:25-26`, `vandaag/open.mjs:15`, `dag/routes.mjs:37`, `dag/routes.mjs:42-43`, `vandaag/takenlijst.mjs:48-83` |
| kansen en offertes | `GET /api/opvolgen` (deals en dossiers) en offertes bij de deadlines | `vandaag/open.mjs:525`, `dag/routes.mjs:878-879` |
| geld (facturen, care) | `GET /api/facturen`, `/api/factureerbaar`, `/api/care`, `urenNietGoedgekeurd`, `eurTekst` | `vandaag/open.mjs:19`, `vandaag/open.mjs:545-546`, `server.mjs:632` |
| klanten | `GET /api/klanten`, `/api/klanten/:id`, `/:id/contact` voor de briefing en de klantnamen | `dag/routes.mjs:389`, `dag/routes.mjs:457`, `dag/routes.mjs:1124` |
| regels-en-ketens | `GET /api/ketens`, `pagina` uit `ketens/schrijf.mjs`, `leesRegelRijen` voor de Signalen | `vandaag/open.mjs:524`, `vandaag/doorzet.mjs:22`, `server.mjs:631` |
| notities | `POST /api/notities`, `meetingUuid`, `voorbereidingUuid` | `vandaag/doorzet.mjs:24`, `dag/routes.mjs:31`, `dag/routes.mjs:628` |
| werknemers-en-locatie | `huidigeStand` voor naar huis | `dag/routes.mjs:30`, `dag/routes.mjs:1058` |
| prive (fit) | `isFitEigenaar` voor Klaargezet en facturen; `GET /api/fit` op het startscherm; `scripts/meldingen.mjs` zet ook de schakelaars `cc.push.fit-ochtend` en `cc.push.fit-avond` van de Fit-coach (beschreven in PRV-02) | `klaargezet.mjs:9`, `server.mjs:626`, `app.js:6978`, `scripts/meldingen.mjs:8`, `scripts/meldingen.mjs:17` |
| mail (DZT Mail), de push | De VAPID-sleutel maakt `npm run mail -- push`; het script `scripts/meldingen.mjs` verwijst ernaar als de sleutel ontbreekt en verwijst voor het aanmelden van een toestel naar Mail, Instellingen | `scripts/meldingen.mjs:10`, `scripts/meldingen.mjs:43`, `scripts/mail.mjs:51` |
| platform | `openDb` met de rol `eigenaar` uit `db.mjs` en `leesGeheim` uit `geheimen.mjs` voor `scripts/meldingen.mjs`; `audit`, `eis`, `mag`, `vlag` uit `hulp.mjs`; `stuurPush`, `werkStil`, `commandLink` uit `push.mjs`; `telModel`; de router en de sloten in `server.mjs` | `scripts/meldingen.mjs:13-14`, `vandaag/open.mjs:9`, `meldingen/bundel.mjs:23-24`, `dag/lijst.mjs:17` |
| Andere modules die `agenda.mjs` gebruiken | ketens (Plan dit), groei, fit, kantoorscherm, locatie, amex, de uren-automaat | `server.mjs:2023-2024`, `server.mjs:2054`, `server.mjs:2250`, `server.mjs:2340`, `server.mjs:2388` |

## Extern

| Dienst | Wat erheen gaat en terugkomt | Vindplaats |
|---|---|---|
| Google Calendar | lezen van de primaire agenda; potlood en plan schrijven één item | `agenda.mjs:58`, `agenda.mjs:152` |
| Google OAuth | koppelen en intrekken | `agenda.mjs:100-134` |
| Gmail (via DZT Mail) | QR, lijst, bijlage en parkeerticket vers lezen; concepten | `dag/routes.mjs:286`, `dag/routes.mjs:774-775`, `dag/routes.mjs:801`, `dag/routes.mjs:833` |
| Google Routes | begin, bestemming en vertrektijd; rijtijd met en zonder verkeer | `dag/routes.mjs:233-241` |
| Nominatim (OpenStreetMap) | alleen een plaatsnaam en land | `dag/routes.mjs:193-196` |
| MET Norway | coördinaten afgerond op twee decimalen | `dag/routes.mjs:209` |
| OpenStreetMap-tegels | alleen tegelnummers | `dag/routes.mjs:980` |
| Linear | open tickets van team Service, afgerond vandaag, een nieuw issue bij Doorzetten | `dag/routes.mjs:71-74`, `dag/routes.mjs:262`, `vandaag/doorzet.mjs:117` |
| Notion (of de opslag achter `notion`) | de to-do-lijst, een todo of ketenstap keuren | `vandaag/todo.mjs:69`, `vandaag/doorzet.mjs:45`, `vandaag/doorzet.mjs:54` |
| Claude (model) | de kern per mail, de deelnemerslijst uit een plaatje, de meetingvoorbereiding, de achtergrond van een agendapunt, de denktank | `server.mjs:619`, `dag/lijst.mjs:111`, `server.mjs:1687-1689`, `dag/denktank.mjs:185` |
| Pushdienst (Web Push) | titel, regel, link en knoppen naar de toestellen van de eigenaar | `meldingen/bundel.mjs:101-111` |

## Claude (MCP)

De tools staan in `mcp-tools.mjs` en `urenmcp/mcp.mjs` (modules assistent-en-gesprek en uren-mcp); ze roepen deze routes aan:

| Tool | Route | Vindplaats |
|---|---|---|
| `open_lezen` | `GET /api/open` | `mcp-tools.mjs:101` |
| `dashboard_lezen` | `GET /api/open` met `dashboard`; voor een collega `GET /api/mijnwerk` met `werkDashboard` | `mcp-tools.mjs:112`, `urenmcp/mcp.mjs:1121` |
| `dag_lezen` | `GET /api/moment`, `GET /api/dag` | `mcp-tools.mjs:90` |
| `todo_maken`, `todo_lezen`, `todo_ongedaan`, `todo_status` | `POST /api/todo`, `GET /api/todo` | `mcp-tools.mjs:192`, `mcp-tools.mjs:212`, `mcp-tools.mjs:304`, `mcp-tools.mjs:309` |
| `takenlijst_lezen`, `takenlijst_afvinken` | `GET /api/takenlijst`, `POST /api/takenlijst` | `urenmcp/mcp.mjs:1126`, `urenmcp/mcp.mjs:1131` |
