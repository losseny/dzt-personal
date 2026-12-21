# Privé: koppelingen

**Module:** [Privé](prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module ervan gebruikt of eraan geeft | Vindplaats |
|---|---|---|
| Learning | De CEO-route in Learning toont het leertraject van Groei en roept `/api/leren` aan; de server bouwt `/api/learningceo` uit `GET /api/leren` en `GET /api/groei`. De gedeelde leermotor `leren/motor.mjs` levert keuring, poging-lus, werkdagen en herhaling | `server.mjs:1015-1035`, `learning.js:203-205`, `learning.js:860-950`, `learning/ceo.mjs:4-12`, `groei/leren.mjs:22-24` |
| Vandaag en dag | Je dag leest `/api/fit` (moment Gym), `/api/lerenkort` en Financiën kort; de agenda (`leesAgenda`, `plusDagen`) voor de Fit-waarneming en het rapport | `app.js:6978-6979`, `app.js:3642`, `app.js:3774`, `server.mjs:2054`, `server.mjs:2250`, `groei/rapport.mjs:17` |
| Home (portaal) | Home toont drie regels Geld uit `GET /api/financienkort` | `portaal/portaal.js:177-191` |
| Schil | Het menu van het portaal met Strategie, Groei, Fit 2027 en Financiën | `dzt-schil.js:687`, `dzt-schil.js:691` |
| Command | De schermen Fit, Verbouwing en Groei staan in `app.js`; `scherm_toon` met de blokken `groei`, `leren` en `financien` | `app.js:368`, `app.js:3942-3944` |
| Kantoor-motor | De board-tips krijgen de kwartaalstand (PRV-37); Groei toont de kaart met board-tips; het rapport leest `board_tip`; `zakelijkVoorChief` filtert de agenda voor het rapport | `kantoor/tips.mjs:91-92`, `app.js:9800`, `groei/rapport.mjs:122`, `groei/rapport.mjs:15` |
| Mail naar werk | Het denkblok van 30 minuten gebruikt `werkblokVoorstel` en `zetWerkblok` uit `mail/planblok.mjs`; de modellen lopen via `vraagClaudeCli` uit `mail/weging.mjs` | `server.mjs:1010-1011`, `groei/leren.mjs:235`, `groei/rapport.mjs:195` |
| Kantoor-motor (onderzoek) | De vorm artikel van de leerbatch gebruikt `vraagClaudeOnderzoek` uit `kantoor/motor.mjs` | `groei/leren.mjs:239` |
| Achtergrond en AI | `elke(...)` voor de vier taken; `stuurPush`, `commandLink`, `stilUur` uit `push.mjs` | `server.mjs:2052-2053`, `server.mjs:2242`, `server.mjs:2249`, `fit/coach.mjs:15`, `groei/rapport.mjs:14` |
| Bank en Amex, Facturen, Offertes, Inkoop | Financiën leest bank, Amex, facturen, offertes en open inkoopfacturen; gebruikt `OPEN_CENT` en `tegenpartij` uit `bank.mjs` en `parseEur` uit `geld.mjs` | `financien/routes.mjs:16-17`, `financien/routes.mjs:39-61`, `financien/routes.mjs:106-110` |
| Uren | De historie van Financiën gebruikt `leesBestand` en `leesDatum` uit `urenimport.mjs` | `financien/routes.mjs:18` |
| Sales (kansen) en Opvolgen | Financiën leest de Notion-pipeline via `pipeline()` van de server; Strategie koppelt aan `deal` | `financien/routes.mjs:10-11`, `financien/routes.mjs:69`, `strategie/routes.mjs:17` |
| Notion-archief | De import van Strategie leest `notion_archief` | `scripts/strategie.mjs:1-4` |
| Assistent en gesprek | De MCP-server registreert de tools van deze module alleen lokaal | `mcp.mjs:274`, `mcp-tools.mjs:69-73` |
| Uitrol en bewaking | De scripts `fit`, `verbouwing`, `groei`, `strategie`, `meldingen` en de back-up | `scripts/fit.mjs`, `scripts/verbouwing.mjs`, `scripts/groei.mjs`, `scripts/strategie.mjs`, `scripts/meldingen.mjs`, `backup.mjs:135-158` |
| Identiteit | Het recht `cc.eigenaar` en `EIGENAAR` | `fit/routes.mjs:17` |

## Extern

| Dienst | Wat erheen gaat en wat terugkomt | Vindplaats |
|---|---|---|
| Google Agenda (lezen) | Fit leest de gekoppelde afspraken; het rapport leest het agendapatroon; schrijven nooit (het denkblok gaat via Mail naar werk) | `fit/coach.mjs:137`, `groei/rapport.mjs:124-125` |
| Web Push | De coach en het rapport sturen een push naar de toestellen van de eigenaar | `fit/coach.mjs:105-113`, `groei/rapport.mjs:237-247` |
| Claude (CLI, `sonnet` en `opus`) | Leerstukken, antwoorden op vragen, het rapport | `groei/leren.mjs:233-240`, `groei/leren.mjs:367-370`, `groei/rapport.mjs:193-196` |
| Websites (WebSearch en een controle op de link) | Alleen bij de vorm artikel: zoeken en controleren of een bron bereikbaar is | `groei/leren.mjs:108`, `groei/leren.mjs:263` |
| Harvest (lezen) | Facturen voor het dashboard, met de sleutel `uren-harvest-token` via de server | `financien/routes.mjs:62-65` |
| Notion (pipeline, via de server) | De deals voor het dashboard | `financien/routes.mjs:68-70` |
| Python met PyMuPDF (lokaal) | Hoofdstukken uit een eigen PDF of EPUB | `groei/leren.mjs:483-500` |

## Claude (MCP-tools van deze module)

| Tool | Wat | Vindplaats |
|---|---|---|
| `groei_lezen`, `groei_vinken`, `groei_stap_klaar`, `groei_punt_toevoegen` | Groei lezen en op het woord van de eigenaar bijwerken (PRV-20) | `mcp-tools.mjs:474`, `486`, `497`, `506` |
| `leren_stuk_lezen` | De tekst van een leerstuk (PRV-20) | `mcp-tools.mjs:517` |
| `financien_lezen`, `begroting_zet` | Dashboard lezen, begroting zetten (PRV-38) | `mcp-tools.mjs:543`, `556` |
| `strategie_lezen`, `strategie_vastleggen` | Strategie lezen en vastleggen (PRV-42) | `mcp-tools.mjs:572`, `587` |

Alle tools alleen in de lokale stdio-MCP (`mcp.mjs:274`), nooit in de koppeling op afstand.
