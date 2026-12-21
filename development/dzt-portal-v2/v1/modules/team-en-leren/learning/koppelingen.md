# Learning: koppelingen

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat Learning van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| Server | `eis`, `vlag`, `audit`, `mag`, `isId`, `Fout`, `klantInTekst` uit `hulp.mjs`; de hosts, de router, `ZONDER_BON`, de grenzen per verzoek | `learning/routes.mjs:13`, `learning/kennis.mjs:15`, `server.mjs:231-235`, `server.mjs:1116`, `server.mjs:1621` |
| Privé (Groei) | `isFitEigenaar` uit `fit/routes.mjs`; `DZT_PROFIEL` uit `groei/route.mjs`; `leesBoek` uit `groei/leren.mjs` om een PDF te lezen; de CEO-route leest `GET /api/leren` en `GET /api/groei` | `learning/routes.mjs:14`, `learning/route.mjs:12`, `learning/kennis-aanpassen.mjs:160`, `server.mjs:1032-1036` |
| Service | `pakOp` en `poolVoor` (stagepool), `mijnWerk`, `STATUS_NAAM`, `WERK_VLAG`, `SCHRIJVER_VLAG`, `SERVICE_URL` voor het dagplan | `learning/routes.mjs:23`, `learning/dagplan.mjs:14-18` |
| Facturen | `maakPdf`, `ASSETS`, `POPPINS` uit `factuur_pdf.mjs` voor het stageverslag | `learning/routes.mjs:21`, `learning/stage.mjs:15` |
| Achtergrond en AI | `stuurPush`, `keurInschrijving` uit `push.mjs`; `telModel` uit `achtergrond.mjs`; `filterStap` uit `privacyfilter.mjs`; `metRoute`, `modelVoor`, `foutSoort` uit `ai-route.mjs` | `learning/push.mjs:12`, `learning/routes.mjs:25`, `learning/kennis-aanpassen.mjs:20-22` |
| Kantoor-motor | `vraagClaudeOnderzoek` (model met WebSearch) voor lesstof en filmpjes | `learning/stof.mjs:204` |
| Mail-kern | `vraagClaudeCli` uit `mail/weging.mjs` voor het model zonder gereedschap | `learning/stof.mjs:212`, `learning/stof.mjs:527` |
| Assistent en gesprek | `keurBoom` uit `vraagdzt/boom.mjs` voor een Beslisboom | `learning/kennis.mjs:16` |
| Team-MCP | De zoekcode `urenmcp/kenniszoek.mjs` in de export | `learning/kennis-export.mjs:15` |
| Schil | `h`, `vul`, `toast`, `api`, `dztOffline` uit `dzt-schil.js`; `dzt-app.css`; `inbox.js` (het belletje) | `learning.html:6-7`, `learning.html:134`, `learning.js:26` |

## Wat andere modules van Learning gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| Uren | `learning.urenkeurder`, `learning.op_stage` voor wie de week keurt; `learning.dagplan_af` en `UREN`, `KLUSSEN` voor urenvoorstellen uit het dagplan; de startdatum uit `learning.profiel` in `GET /api/ik` | `uren.mjs:624-631`, `uren.mjs:772-777`, `server.mjs:678` |
| Uren, Home, Profiel en team, Kantoor, HR, Samenwerking | `inLearning` als helper voor een transactie met de RLS-instellingen | `urenapp/routes.mjs:25`, `team/jedag.mjs:22`, `kantoor/vraag.mjs:21`, `kantoor/feedback.mjs:14`, `kantoor/dashboardkeuze.mjs:10`, `hr/cijfers.mjs:11`, `releases/releases.mjs:10` |
| Profiel en team | Het dagplan (`dagplan`, `heeftDagplan`, `taakIn`) voor Je dag; `learning.dagtaak`, `learning.nieuws`, `learning.doel`; `GET /api/learningstatus` voor de watchtower; Learning telt in het seizoen | `team/jedag.mjs:22-23`, `team/jedag.mjs:67`, `team/jedag.mjs:94-97`, `server.mjs:640-642`, `migraties/1110-seizoen-learning.sql:31-36` |
| Assistent en gesprek (Vraag DZT van oktober, `kantoor/vraag.mjs`; tot 21 december 2026 bij kantoor-motor) | `PROFIEL` en het dagplan in Vraag DZT van oktober | `kantoor/vraag.mjs:20-23` |
| HR en offboarding | Opdrachten en stukken per persoon in de cijfers | `hr/cijfers.mjs:29-32`, `hr/cijfers.mjs:63-70` |
| Service | `KENNIS_VLAG`, `KENNIS_LINK`, `recordTekst`, `bewaarKennis` (Bewaar als template, troubleshoot, support) | `werk/support.mjs:25`, `werk/support.mjs:33`, `werk/troubleshoot.mjs:21-22`, `werk/projecten.mjs:22`, `klus/templates.mjs:20` |
| Zoeken en inbox | De kennisbank in Zoeken (`KENNIS_VLAG`, `KENNIS_LINK`); de inbox krijgt regels van de triggers op `learning.inlevering`, `learning.extra`, `learning.nieuws` | `zoek/zoek.mjs:28`, `zoek/zoek.mjs:33`, `migraties/1105-inbox-breed.sql:27-70` |
| Assistent en gesprek | MCP-tool `learning_status`; scherm-blok `learning`; Vraag DZT roept `POST /api/learningkennisvraag` aan en leest `kennis_item` | `mcp-tools.mjs:416`, `scherm/kern.mjs:34`, `vraagdzt/vraag.mjs:142` |
| Team-MCP | `kennis_zoeken`, `kennis_onderhoud`, `kennis_aanpassen`, `kennis_schrijven`, `kennis_bijlagen`, `kennis_bijlage_lezen`, `kennis_bijlage_toevoegen`; `kennisLink`, `BIJLAGE_VLAG`, `bijlageSchrijver` | `urenmcp/mcp.mjs:52-53`, `urenmcp/mcp.mjs:1295-1340` |
| Mail-naar-werk, Notion-archief | `blokkenNaarTekst` | `mail/todo-db.mjs:114`, `notion-archief/archiveer.mjs:14` |
| Command | Het menu-item Learning, Je dag met het dagplan en de link naar de handleidingen | `app.js:256-258`, `app.js:552`, `app.js:590`, `app.js:1298-1412` |
| Home | De tegel en de taken uit `GET /api/learning?kort=1`; de werker `/learning-sw.js` | `portaal/portaal.js:41`, `portaal/portaal.js:51`, `portaal/portaal.js:258`, `portaal/portaal.js:329` |
| Schil | Learning in het modulemenu voor het team (niet finance, partner, marketing, klant); de link van de oude adressen naar het portaal; de kopie van de kennisbank | `dzt-schil.js:661`, `dzt-schil.js:684`, `dzt-schil.js:1297-1312`, `dzt-schil.js:246` |

## Extern

| Dienst | Wat gaat erheen en terug | Vindplaats |
|---|---|---|
| Claude (CLI) | Prompts voor lesstof, vijf vragen, Vraag erover, de AI-controle, Vraag de kennisbank en Aanpassen (met foto's via stream-json); antwoordtekst terug | `learning/stof.mjs:202-213`, `learning/stof.mjs:525-528`, `learning/kennis-aanpassen.mjs:99-129` |
| Websites van de allowlist | De linkcontrole haalt elke bron op (HTTP 200, geen betaalmuur) | `leren/motor.mjs:85-101`, `learning/route.mjs:30-36` |
| YouTube | oEmbed om een video te keuren; de thumbnails van `i.ytimg.com` in de schil | `learning/stof.mjs:266-278`, `server.mjs:1185` |
| Linear | Het dagplan leest de tickets van de stagiair als Werk uit staat (alleen lezen) | `learning/dagplan.mjs:113-117` |
| Notion | Alleen de laatste import, met de leessleutel | `learning/kennis.mjs:508-525` |
| Web Push | De herinnering via de gedeelde `stuurPush` | `learning/push.mjs:54` |
| Cloudflare Access | De identiteit op `learning.dztechnologies.dev` (eigen AUD) | `server.mjs:412`, `server.mjs:428` |

## Claude (MCP)

- `learning_status` (gesprekstools, `mcp-tools.mjs:416`): leest `GET /api/learningstatus`; module Assistent en gesprek.
- De tools `kennis_*` van de team-MCP (`urenmcp/mcp.mjs:1295-1340`) roepen de kennisroutes aan; module Team-MCP. Het enum van `kennis_schrijven` kent acht soorten, de route tien (`urenmcp/mcp.mjs:1321`, `learning/kennis.mjs:170`).
