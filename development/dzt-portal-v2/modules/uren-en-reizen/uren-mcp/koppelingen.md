# Uren-MCP: koppelingen

**Module:** [Uren-MCP](uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules: wat deze module van hen gebruikt

De tools roepen routes aan via `intern` (`server.mjs:1276`) en `lees` (`urenmcp/mcp.mjs:176`). De indeling in modules volgt [aanpak/indeling.md](../../../aanpak/indeling.md); bij een route in `server.mjs` of in een gedeelde map is de module afgeleid van het onderwerp.

| Module | Routes en imports | Gebruikt in |
|---|---|---|
| Uren | `GET /api/uren` (`server.mjs:698`), `POST /api/uren` (`server.mjs:699`), `PUT /api/uren/:id` (`server.mjs:708`), `GET /api/weken` (`uren.mjs:789`), `POST /api/urenreis` (`urenapp/routes.mjs:371`); imports `PRIVE`, `maandagVan`, `amsterdamDatum` uit `uren.mjs` (`urenmcp/mcp.mjs:47`); de tabel `uur` met `bron = 'claude'` | MCP-10 tot en met MCP-13 |
| Stamgegevens in `server.mjs` | `GET /api/lijsten` (`server.mjs:697`), `POST /api/klanten` (`server.mjs:831`) | MCP-09, `klantVan`, `projectVan`, MCP-54 |
| Service | `GET /api/werk` (`werk/routes.mjs:256`), `GET /api/werk/:id` (`werk/routes.mjs:317`), `PUT /api/werk/:id` (`werk/routes.mjs:439`), `POST /api/werk` (`werk/routes.mjs:623`), `POST /api/werk/:id/opmerking` (`werk/routes.mjs:595`), `POST /api/werk/:id/uren` (`werk/routes.mjs:770`), `GET /api/mijnwerk` (`werk/routes.mjs:311`); imports `TEAM` uit `werk/routes.mjs` en `GEEN_CONTRACT_TEKST` uit `werk/kern.mjs` (`urenmcp/mcp.mjs:48-49`) | MCP-11, MCP-14 tot en met MCP-23, MCP-27 |
| Projecten | `GET /api/projectstappen` (`werk/projecten.mjs:960`), `PUT /api/projectstappen/:id` (`werk/projecten.mjs:838`), `GET` en `POST /api/projectstappen/:id/opmerkingen` (`werk/projecten.mjs:979`, `werk/projecten.mjs:996`), `GET /api/werkprojecten` (`werk/projecten.mjs:276`), `GET` en `PUT /api/werkprojecten/:id` (`werk/projecten.mjs:336`, `werk/projecten.mjs:496`), `POST /api/werkprojecten/:id/stappen` (`werk/projecten.mjs:806`), `PUT /api/projectfases/:id` (`werk/projecten.mjs:617`), `POST /api/projectfases/:id/af` (`werk/projecten.mjs:653`), `POST /api/projectlog/:id` (`werk/projectlog.mjs:36`) | MCP-19 tot en met MCP-21, MCP-24 tot en met MCP-26, MCP-30, MCP-31, MCP-34 |
| Project-documenten | `GET` en `POST /api/projectdocumenten/:id` (`documenten/routes.mjs:62`, `documenten/routes.mjs:74`), `PUT /api/projectdocument/:id` (`documenten/routes.mjs:103`), `GET` en `POST /api/projectdoc/:id` (`werk/projectdoc.mjs:235`, `werk/projectdoc.mjs:321`), `POST` en `PUT /api/projectdocpunt/:id` (`werk/projectdoc.mjs:190`, `werk/projectdoc.mjs:200`), `PUT /api/projectdocrij/:id` (`werk/projectdoc.mjs:333`) | MCP-32, MCP-33, MCP-35 tot en met MCP-37 |
| Orders en PO | `GET /api/inkooporders/:id` (`inkooporder/inkooporder.mjs:129`), `GET` en `POST /api/inkoopordertaak/:id` (`inkooporder/inkooporder.mjs:137`, `inkooporder/inkooporder.mjs:147`) | MCP-28, MCP-29 |
| Kansen | `GET /api/kansen/:id` (`salesdb/kansen.mjs:296`), `POST /api/kansen` (`salesdb/kansen.mjs:307`) | MCP-27 |
| Vandaag en dag | `GET` en `POST /api/takenlijst` (`vandaag/takenlijst.mjs:57`, `vandaag/takenlijst.mjs:64`); import `werkDashboard` uit `vandaag/dashboard.mjs` (`urenmcp/mcp.mjs:50`) | MCP-15 tot en met MCP-17 |
| Learning | `GET /api/learningkennis` (`learning/kennis.mjs:374`), `POST /api/learningkennisschrijf` (`learning/kennis.mjs:379`), `POST /api/learningkennisaanpassen` (`learning/kennis-aanpassen.mjs:143`), `GET /api/learningkennisbijlagen` (`learning/kennis.mjs:457`), `GET` en `POST /api/learningkennisbijlage` (`learning/kennis.mjs:464`, `learning/kennis.mjs:474`); imports `kennisLink`, `BIJLAGE_VLAG`, `bijlageSchrijver` (`urenmcp/mcp.mjs:52-53`) | MCP-38 tot en met MCP-45 |
| Offertes | `GET /api/producten` (`producten.mjs:273`), `POST /api/offerteconcept` (`offerte-uit-mail.mjs:122`), `POST /api/offertes/:id/pdf` (`sales.mjs:1078`), `GET /api/conceptoffertes` en `/:id` (`sales.mjs:1123`, `sales.mjs:1130`) | MCP-46 tot en met MCP-48 |
| Klantportaal (webofferte) | `POST /api/offertes/:id/webupload` (`webofferte/webofferte.mjs:258`), `POST /api/webuploads/:id/publiceer` (`webofferte/webofferte.mjs:270`) | MCP-49, MCP-50 |
| Klanten | `GET /api/werkklanten` (`klanten/team.mjs:91`), `GET /api/werkklant/:id` (`klanten/team.mjs:110`), `GET /api/werkklant/:id/feiten` (`klanten/team.mjs:208`); imports `feitenTekst`, `compact` uit `klanten/feiten.mjs` (`urenmcp/mcp.mjs:56`) | MCP-51 tot en met MCP-54, MCP-06 |
| Zoeken en inbox | `GET /api/zoek` (`zoek/zoek.mjs:214`); import `MODULES` (`urenmcp/mcp.mjs:55`) | MCP-55 |
| Notities | `GET /api/notities` (`notities.mjs:90`), `GET /api/notities/:id` (`notities.mjs:107`), `POST /api/notities` (`notities.mjs:265`), `POST /api/notities/:id/aanvullen` (`notities.mjs:304`) | MCP-56 tot en met MCP-59 |
| Kantoor-hulp (feedback) | `GET /api/feedback` (`kantoor/feedback.mjs:159`), `POST /api/feedback` (`kantoor/feedback.mjs:194`) | MCP-60, MCP-62 |
| Samenwerking (releases) | `GET /api/releases` (`releases/releases.mjs:18`) | MCP-61 |
| Facturen | `GET /api/facturen` (`facturen.mjs:260`), `GET /api/facturen/:id` (`facturen.mjs:302`), `POST /api/facturen` (`facturen.mjs:327`); imports `DUBBEL_CONCEPT`, `INVULVELD`, `BTW_TWIJFEL`, `totalen` (`urenmcp/mcp.mjs:57`) | MCP-63 tot en met MCP-65 |
| Schil (huisstijl) | `GET /api/huisstijl` (`huisstijl/routes.mjs:88`), `POST /api/stijldocumenten` (`huisstijl/routes.mjs:98`), `POST /api/stijlmail` (`huisstijl/routes.mjs:154`) | MCP-66 tot en met MCP-68 |
| Identiteit | De Access-keuring per host (`maakWie`, `server.mjs:410-433`) en `eigenaarSlot.poort` (`server.mjs:1301`, `eigenaarslot/slot.mjs:110`) | MCP-01 |
| Gedeelde hulp | `Fout`, `eis`, `isDatum`, `isId`, `mag`, `audit`, `vlag`, `inKring` uit `hulp.mjs` (`urenmcp/mcp.mjs:46`, `urenmcp/limieten.mjs:6`) | overal |

## Andere modules: wat zij van deze module gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| `server.mjs` | `maakUrenTools`, `maakUrenMcpHttp`, `maakLimietRoutes` | `server.mjs:149`, `server.mjs:169`, `server.mjs:934`, `server.mjs:1276` |
| Learning | `zoekKennis` in de toets van Learning; de broncode van `urenmcp/kenniszoek.mjs` wordt als tekst in de offline export van de kennisbank gezet | `learning/toets.mjs:1061`, `learning/kennis-export.mjs:15` |
| Command | Het blok "Claude (koppeling)" in het venster van een account in Beheer roept de twee limietroutes aan; de tag "via Claude" bij een uur | `app.js:2907-2922`, `app.js:2956`, `app.js:708` |
| Uren | De Uren-app toont "via Claude" bij een uur met `bron = 'claude'` | `urenapp/urenapp.js:517` |
| Schil (huisstijl) | De toets van de huisstijl roept de drie stijl-tools aan via de koppeling | `huisstijl/toets.mjs:198-256` |
| Klantportaal (webofferte) | Een commentaar noemt de upload in twee stappen als gemaakt voor deze koppeling | `webofferte/webofferte.mjs:28` |

## Extern

| Partij | Wat erheen en terug gaat | Vindplaats |
|---|---|---|
| Claude bij de collega (de connector) | Binnen: JSON-RPC over `POST /mcp`. Terug: de lijst van tools met beschrijving en schema, de instructie van de server en per aanroep tekst met JSON | `urenmcp/mcp.mjs:1543-1549`, `urenmcp/mcp.mjs:1054` |
| Cloudflare Access | De aanmelding met een eigen Access-app; de server leest de kop `cf-access-jwt-assertion` | `server.mjs:433` |
| De SDK `@modelcontextprotocol/sdk` | `McpServer` en `StreamableHTTPServerTransport` | `urenmcp/mcp.mjs:44-45` |
| `zod` | De schema's van de tools | `urenmcp/mcp.mjs:43` |
| De Gmail-koppeling van de collega | Alleen genoemd in de werkwijze van `ticket_mail_voorbereiden`: Claude zet het concept daar; het portaal doet dat niet | `urenmcp/mcp.mjs:686-689` |
| GitHub | Alleen als tekst: een link in een dev-item moet volgens de beschrijving naar `github.com` wijzen; de tool `huisstijl_lezen` noemt de repo van de huisstijl in zijn beschrijving | `urenmcp/mcp.mjs:1149`, `urenmcp/mcp.mjs:1482` |

De module roept zelf geen externe dienst aan: er staat geen `fetch` in `urenmcp/`.

## Claude (MCP)

Deze module is zelf de MCP-koppeling voor het team. De 59 tools staan in het hoofdbestand per groep en in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) (regels 63 en verder). De eigenaar heeft daarnaast een eigen koppeling in `mcp.mjs`, `mcp-http.mjs` en `mcp-tools.mjs` (module Assistent en gesprek); daar bestaat ook een tool met de naam `dashboard_lezen` (`mcp-tools.mjs:112`).
