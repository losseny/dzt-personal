# Assistent en gesprek: koppelingen

**Module:** [Assistent en gesprek](assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module ervan gebruikt of wat die van deze gebruikt | Vindplaats |
|---|---|---|
| `server` (`db.mjs`) | `openDb` met de rol `eigenaar` in het beheerscript | `scripts/vraag.mjs:4`, `scripts/vraag.mjs:7`, `db.mjs:16-27` |
| `server` | Routes, sloten (`AGENT_ROUTES`, `PORTAAL_PAD`, stagiair), het agent-account in `maakWie` en `gebruiker`, het aansluiten van de briefing en de stroom; `hulp.mjs` (`audit`, `eis`, `mag`, `inKring`, `vlag`) | `server.mjs:16-17`, `server.mjs:83`, `server.mjs:151`, `server.mjs:638`, `server.mjs:1054`, `server.mjs:1316`, `server.mjs:1591`, `server.mjs:1665-1670`, `scherm/routes.mjs:19`, `vraagdzt/vraag.mjs:15` |
| `identiteit` | `maakAccessCheck` uit `access.mjs` voor de assistent-API en de koppeling op afstand | `server.mjs:1768`, `mcp-http.mjs:22`, `mcp-http.mjs:78` |
| `geheimen-en-koppelingen` | `leesGeheim('mcp-agent')` | `mcp-http.mjs:23`, `mcp-http.mjs:76` |
| `achtergrond-en-ai` | Het privacyfilter (`bouwFilter`, `zetTerug`) bij de vraag aan de assistent | `vraagdzt/vraag.mjs:18`, `vraagdzt/vraag.mjs:140-146` |
| `command` | Het scherm `#scherm`, `BLOK_TEKEN`, de pil en `isEigenaar` staan in `app.js`; de blokken `dag`, `concepten`, `concept`, `qr` openen schermen van Command | `app.js:368`, `app.js:3915-4077`, `app.js:3124` |
| `schil` | Het zoekvenster met Vraag DZT, de speler en de duim in `dzt-schil.js` | `dzt-schil.js:714-717`, `dzt-schil.js:1133-1197` |
| `werk-scherm` en `service` | De kaart Wat we al weten, de speler en de duim op het ticketscherm; `GET /api/werk/:id` keurt de tickets; `kennisVoor` en `kennisWoorden` uit `werk/support.mjs` | `werk/scherm.js:1046`, `werk/scherm.js:1269-1305`, `vraagdzt/vraag.mjs:17`, `vraagdzt/vraag.mjs:80`, `vraagdzt/vraag.mjs:206` |
| `zoeken-en-inbox` | `zoek` en `rechten` uit `zoek/zoek.mjs` als laag 2 van Vraag DZT | `vraagdzt/vraag.mjs:16`, `vraagdzt/vraag.mjs:118`, `vraagdzt/vraag.mjs:122` |
| `learning` | `POST /api/learningkennisvraag` als laag 3; `learning/kennis.mjs` keurt een beslisboom met `keurBoom` en zet `regel_aan` terug bij een wijziging; `GET /api/learningstatus` voor het blok en de tool | `vraagdzt/vraag.mjs:142`, `learning/kennis.mjs:16`, `learning/kennis.mjs:209`, `learning/kennis.mjs:233`, `app.js:4007`, `mcp-tools.mjs:423` |
| `vandaag-en-dag` | `GET /api/open`, `GET /api/todo` en `POST /api/todo` (`vandaag/todo.mjs`), `GET /api/moment`, `GET /api/dag`, `dashboard` uit `vandaag/dashboard.mjs`, `PRIVESPORT` uit `vandaag/dag.mjs` | `scherm/routes.mjs:122`, `mcp-tools.mjs:18`, `mcp-tools.mjs:95-97`, `scherm/kern.mjs:7` |
| `uren` | `PRIVE` uit `uren.mjs` in de privé-toets; de urentools van de lokale koppeling roepen `/api/uren` en `/api/rapport` aan | `scherm/kern.mjs:6`, `mcp.mjs:74`, `mcp.mjs:80`, `mcp.mjs:94` |
| `mail-kern` | Mailgesprekken en berichten voor `GET /api/project`; `mail.actor`; de inbox voor de briefing; `/api/v1/koppeling/*` voor de mailtools | `scherm/routes.mjs:95`, `server.mjs:1669`, `mcp-tools.mjs:289`, `mcp-tools.mjs:296`, `mcp-tools.mjs:302` |
| `mail-weging-en-concepten` | `priveGesprek` uit `mail/concepten-ai.mjs`, `lijktPrive` uit `mail/acties.mjs`; de routes `/api/v1/concepten` en `/api/v1/drafts` voor de concepttools | `scherm/routes.mjs:21`, `scherm/kern.mjs:8`, `mcp-tools.mjs:128`, `mcp-tools.mjs:153-166`, `mcp-tools.mjs:188` |
| `mail-naar-werk` | De koppelregel achter `gesprek_lezen` en `gesprek_koppelen` (volgens de beschrijving) | `mcp-tools.mjs:293-300` |
| `klanten` | `inkoopOrde` en `GET /api/klanten/:id` voor `GET /api/project`; `feitenTekst` en `compact` uit `klanten/feiten.mjs`; `voorstelUit` en `SOORTEN` uit `klanten/documenten.mjs`; de routes voor de klanttools en `rapport_opslaan` | `scherm/routes.mjs:22`, `scherm/routes.mjs:123`, `mcp-tools.mjs:19`, `mcp.mjs:20`, `mcp.mjs:243` |
| `projecten` | De fase en blokkades per project in `GET /api/project` (via het klantprofiel) | `scherm/routes.mjs:136-141` |
| `project-documenten` | `projectdoc_kabel` voor de kabelkaart | `vraagdzt/vraag.mjs:90-91` |
| `kansen` | `GET /api/opvolgen` in de briefing | `assistent/briefing.mjs:207` |
| `offertes` | `GET /api/offertes` in de briefing; `/api/offerteconcept`, `/api/offertes/:id/pdf`, `/api/producten`, `/api/offertevoorbeeld`, `/api/offerteimport`, `/api/offertes/:id/status` in de tools | `assistent/briefing.mjs:208`, `mcp.mjs:137-139`, `mcp.mjs:150`, `mcp.mjs:207`, `mcp.mjs:211`, `mcp-tools.mjs:383` |
| `orders-en-po` | `/api/orders` en `/api/orders/:id/po` | `mcp-tools.mjs:349`, `mcp-tools.mjs:368` |
| `klantportaal` | `POST /api/offertes/:id/web` (de webofferte) | `mcp-tools.mjs:402` |
| `regels-en-ketens` | `GET /api/ketens` in de briefing en in `ketenstappen_lezen` | `assistent/briefing.mjs:208`, `mcp-tools.mjs:279` |
| `kantoor-motor` | `leesStand` uit `kantoor/bronnen.mjs` voor de taken in de briefing; `GET /api/boardtips`. De oudere Vraag DZT (`kantoor/vraag.mjs`, ASS-50, sinds 21 december 2026 bij deze module) gebruikt `vraagClaudeStroom` uit `kantoor/motor.mjs` (model zonder tools en zonder MCP) en `noemtKlant` en `verbodenWoorden` uit `kantoor/zoekvraag.mjs`; het toetsbestand `kantoor/toets-vraag.mjs` hoort bij kantoor-motor | `server.mjs:188`, `server.mjs:1668`, `mcp-tools.mjs:412`, `app.js:4060`, `kantoor/vraag.mjs:24`, `kantoor/vraag.mjs:106`, `kantoor/motor.mjs:88` |
| `profiel-en-team` | `jedag.voor` levert het dagplan, het doel en de klanten van de week voor de context van de oudere Vraag DZT (ASS-50) | `kantoor/vraag.mjs:115`, `server.mjs:640`, `server.mjs:646` |
| `learning` (oudere Vraag DZT) | `PROFIEL`, `inLearning`, `dagplan` en `dagNL` voor de context en de transacties met rijbeveiliging van de oudere Vraag DZT (ASS-50) | `kantoor/vraag.mjs:20-23`, `kantoor/vraag.mjs:117` |
| `prive` (Fit) | `isFitEigenaar` bepaalt wie bij de oudere Vraag DZT alle vragen leest (ASS-50) | `kantoor/vraag.mjs:19`, `kantoor/vraag.mjs:153`, `fit/routes.mjs:17` |
| `klanten`, `projecten`, `notities`, `learning`, `geheimen-en-koppelingen` | De oudere Vraag DZT leest `klant`, `project`, `dossier_item`, `kennis_item` (de kennisbank) en de Notion-klanten in `externe_bron` voor de context en het klantslot (ASS-50) | `kantoor/vraag.mjs:118-127` |
| `uitrol-en-bewaking` | `GET /api/achtergrond` in de briefing (rondes en Gmail) | `assistent/briefing.mjs:207` |
| `notities` | `/api/notities` voor de notitietools | `mcp.mjs:253-266` |
| `prive`, `hr-en-offboarding`, `chat-en-teambord` | De routes achter de tools van ASS-39 en de blokken `groei`, `leren`, `financien` | `mcp-tools.mjs:466-708`, `app.js:3941-3943` |
| `uren-mcp` | Een tweede MCP-koppeling, voor het team; deelt geen code met deze module in de gelezen bestanden | `server.mjs:269-275`, `server.mjs:1276` |

## Extern

| Partij | Wat erheen gaat en wat terugkomt | Vindplaats |
|---|---|---|
| Cloudflare Access | Inkomend: de JWT in `Cf-Access-Jwt-Assertion` voor de assistent-API en de koppeling op afstand; de keuring haalt de sleutels op (`access.mjs`, niet in deze module) | `assistent/api.mjs:176`, `mcp-http.mjs:42` |
| De app van DZT OS (Surface Duo) | Afnemer van `/api/assistant/v1`; buiten de repo | `assistent/api.mjs:2`, `docs/dzt-os-api-status.md` |
| Claude Code (stdio) | Start `mcp.mjs` op de pc van de eigenaar | `mcp.mjs:12` |
| De Claude-app (Streamable HTTP) | Praat met `mcp-http.mjs` via de tunnel | `mcp-http.mjs:3-7` |
| Google Agenda | Gelezen via de agendalezer van de server voor de briefing en `/agenda` | `server.mjs:1667` |
| Gmail | Alleen via DZT Mail: concepten in Gmail zetten met `concept_maken` | `mcp-tools.mjs:166` |
| Taalmodel | Alleen via `POST /api/learningkennisvraag` bij ASS-42, met het privacyfilter | `vraagdzt/vraag.mjs:139-146` |
| Claude CLI | De oudere Vraag DZT (ASS-50): de prompt met de context via `vraagClaudeStroom`, tekst terug; geen tools en geen MCP | `kantoor/vraag.mjs:104-107`, `kantoor/motor.mjs:88` |
| Linear | De oudere Vraag DZT (ASS-50) leest voor het team het open werk van team Service via de lezer van de server | `kantoor/vraag.mjs:116`, `server.mjs:646` |

## Claude (MCP)

| Tool | Waar | Lokaal | Op afstand | Functionaliteit |
|---|---|---|---|---|
| `uren_projecten`, `uren_lezen`, `uren_overzicht`, `uren_schrijven` | `mcp.mjs:53-95` | ja | nee | ASS-18 |
| `offerte_opstellen`, `offerte_producten` | `mcp.mjs:99-153` | ja | nee | ASS-19 |
| `offerte_importeren` | `mcp.mjs:171` | ja | nee | ASS-20 |
| `rapport_opslaan` | `mcp.mjs:216` | ja | nee | ASS-21 |
| `notities_zoeken`, `notitie_schrijven` | `mcp.mjs:247`, `mcp.mjs:258` | ja | nee | ASS-22 |
| `scherm_toon` | `mcp-tools.mjs:78` | ja | ja | ASS-23 |
| `dag_lezen`, `open_lezen`, `dashboard_lezen` | `mcp-tools.mjs:90-120` | ja | ja | ASS-24 |
| `concepten_lezen` | `mcp-tools.mjs:122` | ja | ja | ASS-25 |
| `concept_maken` | `mcp-tools.mjs:137` | ja (met rapport) | ja (zonder rapport) | ASS-26 |
| `concept_aanpassen` | `mcp-tools.mjs:172` | ja | ja | ASS-27 |
| `todo_maken`, `todo_ongedaan` | `mcp-tools.mjs:192`, `mcp-tools.mjs:304` | ja | ja | ASS-28 |
| `todo_lezen`, `todo_status` | `mcp-tools.mjs:212`, `mcp-tools.mjs:309` | ja | ja | ASS-29 |
| `klant_lezen`, `klant_feiten` | `mcp-tools.mjs:220`, `mcp-tools.mjs:237` | ja | geregistreerd, route 404 | ASS-30 |
| `klant_bijwerken`, `contact_opslaan` | `mcp-tools.mjs:257`, `mcp-tools.mjs:268` | ja | geregistreerd, route 404 | ASS-31 |
| `ketenstappen_lezen` | `mcp-tools.mjs:276` | ja | geregistreerd, route 404 | ASS-32 |
| `mail_zoeken`, `gesprek_lezen`, `gesprek_koppelen` | `mcp-tools.mjs:283-302` | ja | ja | ASS-33 |
| `project_status` | `mcp-tools.mjs:325` | ja | ja | ASS-34 |
| `orders_lezen`, `order_po_koppelen`, `offerte_akkoord` | `mcp-tools.mjs:340-390` | ja | nee | ASS-35 |
| `offerte_webversie` | `mcp-tools.mjs:394` | ja | ja | ASS-36 |
| `board_tips`, `learning_status` | `mcp-tools.mjs:406`, `mcp-tools.mjs:416` | ja | ja | ASS-37 |
| `leg_vast` | `mcp-tools.mjs:425` | ja | ja | ASS-38 |
| groei, leren, financiën, strategie, HR en chat (13 tools) | `mcp-tools.mjs:466-708` | ja | nee | ASS-39 |

"Op afstand" volgt uit `registreerGesprek(server, { api })` zonder schakelaars (`mcp-http.mjs:60`) en `AGENT_ROUTES` (`server.mjs:380-388`). De team-MCP (`urenmcp/`) hoort bij de module uren-mcp.
