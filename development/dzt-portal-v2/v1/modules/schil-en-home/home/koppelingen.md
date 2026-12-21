# Home: koppelingen

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Home is vooral een scherm bovenop andere modules. De module per route hieronder is afgeleid uit de naam van de route en uit [de indeling](../../../aanpak/indeling.md); de routes zelf zijn niet gelezen, dus de toewijzing per route is `[onbekend]` tot de module van die route is beschreven.

## Wat Home van andere modules gebruikt

### Imports in de eigen servercode

| Import | Uit | Vindplaats |
|---|---|---|
| `eis`, `mag` | `hulp.mjs` (module server) | `sectie/sectie.mjs:11`, `volgende/volgende.mjs:10` |
| `DICHT_SQL`, `amsterdam` | `werk/kern.mjs` (module service) | `sectie/sectie.mjs:12` |
| `eis` | `hulp.mjs` (module server) | `kantoor/dashboardkeuze.mjs:8` |
| `isFitEigenaar` (toets op de eigenaar) | `fit/routes.mjs` (module prive, alleen de vindplaats) | `kantoor/dashboardkeuze.mjs:9`, `fit/routes.mjs:17` |
| `inLearning` (context voor de rijbeveiliging) | `learning/stof.mjs` (module learning) | `kantoor/dashboardkeuze.mjs:10`, `learning/stof.mjs:334-340` |

### Routes die de twee eigen routes intern aanroepen

| Eigen route | Leest | Module (afgeleid) | Vindplaats |
|---|---|---|---|
| `GET /api/sectie` | `GET /api/weken` | uren | `sectie/sectie.mjs:64` |
| | `GET /api/mijnwerk` | service | `sectie/sectie.mjs:65` |
| | `GET /api/werkprojecten`, `GET /api/projectaandacht` | projecten | `sectie/sectie.mjs:66-67` |
| | `GET /api/notities` | notities | `sectie/sectie.mjs:68` |
| | `GET /api/kansen` | kansen | `sectie/sectie.mjs:108` |
| | `GET /api/offertes` | offertes | `sectie/sectie.mjs:108` |
| | `GET /api/orders` | orders-en-po | `sectie/sectie.mjs:108` |
| | `GET /api/facturen`, `GET /api/facturenharvest` | facturen, harvest-en-overstap | `sectie/sectie.mjs:134-135` |
| | `GET /api/marketing` | marketing-en-content | `sectie/sectie.mjs:136` |
| | `GET /api/ritten` | ritten-en-reiskosten | `sectie/sectie.mjs:137` |
| | `/api/v1/werklijst`, `/api/v1/concepten` via `mail.route` | mail-kern, mail-weging-en-concepten | `sectie/sectie.mjs:163`, `server.mjs:1057` |
| | `GET /api/learning` | learning | `sectie/sectie.mjs:176` |
| `GET /api/volgende` | `/api/v1/concepten?teller=1` via `mail.route` | mail-weging-en-concepten | `volgende/volgende.mjs:39`, `server.mjs:1059` |
| | `GET /api/kantoor` | kantoor-motor | `volgende/volgende.mjs:40` |
| | `GET /api/orders` | orders-en-po | `volgende/volgende.mjs:41` |
| | `GET /api/marketing` | marketing-en-content | `volgende/volgende.mjs:42` |
| | `GET /api/feedback` | kantoor-hulp | `volgende/volgende.mjs:43` |

### Routes die de schermen aanroepen

| Scherm of blok | Routes | Module (afgeleid) | Functionaliteit |
|---|---|---|---|
| Home, basis | `/api/ik` | identiteit, server | HOM-01 |
| Uren op Home, Je dag | `/api/weken`, `/api/uren`, `/api/agenda`, `/api/agendakoppeling`, `/api/urenpush` | uren | HOM-04, HOM-06, HOM-22, HOM-46 |
| Mijn werk, Wacht op jou, tickets | `/api/mijnwerk`, `/api/werk/:id`, `/api/werk/:id/oppakken`, `/api/werkwie`, `/api/werkupdate`, `/api/supportdienst` | service | HOM-07, HOM-08, HOM-14, HOM-20, HOM-25 |
| Projecten | `/api/werkprojecten`, `/api/projectaandacht`, `/api/projectstappen/:id` | projecten | HOM-18, HOM-19, HOM-24, HOM-25 |
| Onderweg | `/api/ontvangst` | project-uitvoering | HOM-05 |
| Learning | `/api/learning?kort=1` | learning | HOM-03, HOM-05 |
| Seizoen, Nieuws, profiel, Team, Wie is waar, aanwezigheid | `/api/seizoen`, `/api/jedag`, `/api/profiel`, `/api/profielen`, `/api/profielfoto`, `/api/wieiswaar`, `/api/aanwezigheid` | profiel-en-team | HOM-11, HOM-12, HOM-21, HOM-37 tot en met HOM-40 |
| Postvak, Mijn todo's | `/api/inbox`, `/api/eigentodo` | zoeken-en-inbox | HOM-10, HOM-13 |
| Teambord, Bericht | `/api/teambord`, `/api/teambordsync`, `/api/chat` | chat-en-teambord | HOM-39, HOM-41 |
| Open, zaken, documenten bij afspraken | `/api/open`, `/api/overzicht`, `/api/meetingvoorbereiding`, `/api/klaargezet`, `/api/todo` | vandaag-en-dag (`/api/todo` en `/api/overzicht`: `[onbekend]`) | HOM-03, HOM-16, HOM-24, HOM-25, HOM-26 |
| Ketens | `/api/ketens` | regels-en-ketens | HOM-16 |
| Mail: gesprek, voorstellen, concepten | `/api/v1/threads/:id`, `/api/v1/threads/:id/done`, `/api/v1/concepten` en wat eronder hangt, `/api/v1/drafts/:id` | mail-kern, mail-weging-en-concepten | HOM-16, HOM-17, HOM-27, HOM-48, HOM-50, HOM-51 |
| Kantoor | `/api/kantoor` | kantoor-motor | HOM-27, HOM-49 |
| Feedback en check-in | `/api/feedback`, `/api/feedbackstand`, `/api/feedbackbeeld` | kantoor-hulp | HOM-32, HOM-41 |
| Nieuwe klant, klanten | `/api/nieuweklant`, `/api/nieuweklantnee`, `/api/klanten`, `/api/werkklanten`, `/api/klantbriefing/:id` | klanten (`/api/werkklanten`: `[onbekend]`) | HOM-43, HOM-47, HOM-53, HOM-54 |
| Codex | `/api/codexpublicatie` | samenwerking | HOM-42 |
| Care | `/api/carestart/:id`, `/api/care` | care | HOM-44 |
| AI-werknemers | `/api/werknemers` | werknemers-en-locatie | HOM-45 |
| Klantportaal | `/api/klanttoegang` en wat eronder hangt | klantportaal | HOM-47 |
| Notities | `/api/notities` en wat eronder hangt, `/api/dossier/:id`, `/api/voorbereiden/:id`, `/api/notitiefoto` | notities, verslag-en-opnames (stem) | HOM-52 tot en met HOM-54 |
| Strategie, Geld op Home | `/api/strategie`, `/api/financienkort` | prive | HOM-28, HOM-55 |
| HR | `/api/hr`, `/api/hritem` | hr-en-offboarding | HOM-56 |
| Offertes, Kansen | `/api/offertes`, `/api/kansen` | offertes, kansen | HOM-57, HOM-58 |
| Beveiliging, Orders | `/api/beveiliging`, `/api/orders` | beveiliging, orders-en-po | HOM-25 |
| Kies je dashboard | `/api/dashboardkeuze` | home zelf (`kantoor/dashboardkeuze.mjs`, sinds 21 december 2026; daarvoor kantoor-hulp) | HOM-69 tot en met HOM-71 |

### Uit de schil

| Wat | Vindplaats in Home | Waar het staat |
|---|---|---|
| `h`, `vul`, `toast`, `api` | `portaal/portaal.js:5`, `kies/scherm.js:4` | `dzt-schil.js` (module schil) |
| `dztOffline.pagina`, `.na`, `.uitKopie`, `.wachtrijen`, `.kennisVooraf` | `portaal/portaal.js:12`, `portaal/portaal.js:17`, `portaal/portaal.js:33`, `portaal/portaal.js:37`, `portaal/portaal.js:2768` | `dzt-schil.js` |
| `window.dztSecties` | `portaal/portaal.js:2461` | `dzt-schil.js:693` |
| `window.dztTicket`, `dztZoek`, `dztFeedback`, `dztCheckin`, `dztAvatar`, `dztFbFase`, `dztDatum` | `portaal/portaal.js:479`, `portaal/portaal.js:788`, `portaal/portaal.js:392`, `portaal/portaal.js:398`, `portaal/portaal.js:460`, `portaal/portaal.js:1620`, `portaal/portaal.js:998` | `dzt-schil.js:515`, `dzt-schil.js:1279`, `dzt-schil.js:783`, `dzt-schil.js:836`, `dzt-schil.js:592`, `dzt-schil.js:70` |
| Het menu van de schil (klassen `.portaal-nav`, `.portaal-thema-rij`, knoppen in de kop) | `portaal/portaal.js:855`, `portaal/portaal.js:902-905` | `dzt-schil.js` |
| `window.dztInbox`, `dztInboxKop` | `portaal/portaal.js:406`, `portaal/portaal.js:453` | `inbox.js` (geladen in `portaal/portaal.html:681`) |
| `window.mailSegmenten` | `portaal/portaal.js:1070` | `mailweergave.js` (module mail-kern) |
| `dztSchilwerker` | `portaal/sw.js:29` | `schilwerker.js` (module schil) |
| `/dzt-app.css` | `portaal/portaal.html:7`, `kies/kies.html:6` | module schil |

### Servicewerkers van andere modules

Home registreert `/learning-sw.js`, `/werk-sw.js` en `/uren-sw.js` (`portaal/portaal.js:41-44`, `portaal/portaal.js:1242`). Die bestanden horen bij Learning, Werk en Uren.

## Wat andere modules van Home gebruiken

| Wie | Wat | Vindplaats |
|---|---|---|
| module schil | `GET /api/volgende` voor de knop in de kop | `dzt-schil.js:1025` |
| module schil | De link `/#sectie/<naam>` op de naam van een groep in het menu en de links naar `/#profiel`, `/#team`, `/#concepten` en de andere hashes | `dzt-schil.js:672-691`, `dzt-schil.js:911` |
| module server | Importeert `maakSectieRoutes`, `maakVolgendeRoutes` en `maakDashboardKeuzeRoutes`; serveert de statische paden | `server.mjs:81-82`, `server.mjs:124`, `server.mjs:645`, `server.mjs:1022`, `server.mjs:1194-1195`, `server.mjs:1224` |
| `volgende/toets.mjs` | Leest de kleurregel uit `dzt-schil.js` | `volgende/toets.mjs:12-13` |
| Uren en Learning | Hun oude pushabonnement op scope `/` kan bij de werker van Home terechtkomen | `portaal/sw.js:4-8` |
| Command | Stuurt schermen door naar een plek in het portaal (`portaalPlek` in `app.js`, niet gelezen) | `portaal/toets.mjs:606`, `CLAUDE.md:3876` |

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| Gmail in de browser: links naar een gesprek, Concepten en Verzonden | Het scherm opent een link op `mail.google.com` in een nieuw tabblad; er gaat niets mee behalve het id van het gesprek | `portaal/portaal.js:1028`, `portaal/portaal.js:2014`, `portaal/portaal.js:2059` |
| Google voor de agendakoppeling en de toestemming om te versturen | Het scherm volgt de `url` die `POST /api/agendakoppeling` teruggeeft | `portaal/portaal.js:1873`, `portaal/portaal.js:1992` |
| `claude.ai/code` | Een link naar de sessie op het bord van de AI-werknemers | `portaal/portaal.js:1817` |
| De pushdienst van de browser | Het toestel abonneert zich met de sleutel van de server | `portaal/portaal.js:1265` |

De eigen routes van de module praten met geen externe dienst.

## Claude (MCP)

Geen MCP-tool van deze module gevonden: [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) noemt geen tool bij `portaal`, `sectie`, `volgende` of `kies`. De schermen Strategie en HR noemen in hun tekst dat Claude via een gesprek schrijft (`portaal/portaal.js:2511`, `portaal/portaal.js:2646`); die tools horen bij de modules van die routes.
