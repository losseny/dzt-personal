# Regels en ketens: koppelingen

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| Vandaag en dag | Open toont de signalen in de groep Signalen en filtert ze voor de agent; Vandaag toont de ketens als zaken met Plan dit, Maak huidig en Afvinken; de urgent-push neemt urgente signalen mee; `vrijeMomenten` uit `agenda.mjs` voor Plan dit | `vandaag/open.mjs:256-257`, `vandaag/open.mjs:679-685`, `app.js:7903`, `app.js:7976-8001`, `meldingen/bundel.mjs:50`, `ketens/plan.mjs:7` |
| Vandaag en dag | Doorzetten leest een stap met `pagina` | `vandaag/doorzet.mjs:22`, `vandaag/doorzet.mjs:54-56` |
| Kantoor-motor | Het Kantoor leest de ketens (`leesKetens`), stelt afvinken en een nieuwe stap voor en voert ze uit met `vinkAf` en `maakStap`; Pak op wist zijn vragen (`vergeetVragen`); Plan dit gebruikt `zetConcept` | `kantoor/bronnen.mjs:19`, `kantoor/motor.mjs:29`, `kantoor/motor.mjs:594`, `kantoor/motor.mjs:606`, `ketens/routes.mjs:13`, `ketens/routes.mjs:15`, `kantoor/kern.mjs:302` |
| Mail-kern | De knop Pak op als keten in een gesprek en in de werklijst; `naKlaar` na Klaar op een gesprek; `klantWachtSinds` uit `mail/werklijst.mjs`; het patroon `AUTOMATISCH` uit `mail/regels.mjs` | `app.js:4196-4201`, `app.js:5520-5527`, `server.mjs:461-467`, `ketens/routes.mjs:16`, `ketens/mailsync.mjs:15` |
| Mail-naar-werk | De todo's in Kleine to-do's (`TODO_BRON`, `notionTodo`) die `sluitTodos` sluit; `keten_mail` telt voor DZT Mail als gekoppeld | `ketens/mailsync.mjs:14`, `server.mjs:464`, `migraties/302-keten-mail.sql:2` |
| Mail-weging-en-concepten | `mail_weging` (privé, taak, soort), `mail_actie`, `mail_actie_beleid` | `ketens/routes.mjs:86-87`, `ketens/mailsync.mjs:43-47` |
| Care | De bronnen van `care_verloopt` en `care_moment` | `regels/routes.mjs:25-38` |
| Orders-en-po | `leesOrdersVoorRegels` voor `order_blokkade` | `server.mjs:2287`, `orders/orders.mjs:133` |
| Inkoop | `inkoopfactuur` voor `inkoop_verval` | `regels/routes.mjs:45-46` |
| Project-uitvoering | `pakbon` voor `pakbon_getekend`; `leesBijnaVerlopen` voor `licentie_verloopt`; de licentiemodule gebruikt `drempelVan` | `regels/routes.mjs:41-42`, `regels/routes.mjs:14`, `licentie/licentie.mjs:24` |
| Achtergrond-en-ai | Het register `elke` en `achtergrond.lijst()` als bron van `achtergrond_rood` en `model_faalt`; `SOORT` | `server.mjs:1743`, `server.mjs:2287`, `achtergrond.mjs:41`, `achtergrond.mjs:44` |
| Klanten | `crm_pagina` (migratie 1216) als opslag van de ketens | `ketens/ketens-db.mjs:39` |
| Notion-archief | `notion_archief` als bron van de import | `ketens/ketens-db.mjs:66` |
| Geheimen-en-koppelingen | `leesNotionBron` uit `koppeling.mjs`; de geheimen `notion-lezen` en `notion-cc` | `ketens/routes.mjs:6`, `ketens/schrijf.mjs:10`, `server.mjs:1734-1737` |
| Prive | `isFitEigenaar` uit `fit/routes.mjs` als poort van `/api/regels` en de lezer voor Open | `regels/routes.mjs:12`, `server.mjs:632` |
| Assistent-en-gesprek | De MCP-tool `ketenstappen_lezen`; de briefing toont een tegel Ketting met `/#ketens` | `mcp-tools.mjs:276-279`, `assistent/briefing.mjs:139` |
| Command | Het scherm Ketens, het menu Alles en de doorsturing | `app.js:368`, `app.js:535`, `app.js:115-117` |
| Uitrol-en-bewaking | `scripts/ketens.mjs` staat in `scripts/` | `scripts/ketens.mjs` |
| Server | `audit`, `eis`, `mag`, `vlag`, `Fout` uit `hulp.mjs`; `openDb` uit `db.mjs` | `regels/routes.mjs:11`, `ketens/routes.mjs:7`, `ketens/ketens-db.mjs:12` |

De toetsen van Care, Orders, Licenties, Vandaag en het Kantoor importeren delen van deze module (`care/toets.mjs:80`, `orders/toets.mjs:19`, `licentie/toets.mjs:7`, `vandaag/toets.mjs:911`, `kantoor/toets.mjs:24`, `kantoor/toets.mjs:1147`, `kantoor/toets.mjs:1668`, `kantoor/toets.mjs:1700`).

## Extern

| Dienst | Wat erheen en terug gaat | Vindplaats |
|---|---|---|
| Notion (`api.notion.com`) | Query op de ketens-database, een pagina lezen, velden bijwerken (Status, Afgevinkt, Laatste beweging), een pagina maken; todo's in Kleine to-do's lezen en op Done of Waiting zetten. Met `ketens.postgres` aan beantwoordt `maakKetenHaal` het ketensdeel zelf | `ketens/schrijf.mjs:14`, `ketens/schrijf.mjs:55-60`, `ketens/schrijf.mjs:78`, `ketens/schrijf.mjs:123`, `ketens/mailsync.mjs:51-67`, `ketens/ketens-db.mjs:33` |
| Gmail | Het concept van Plan dit, via `zetConcept` en DZT Mail | `ketens/routes.mjs:158` |
| Google Agenda | De vrije momenten van het team, via `vrijeMomenten` | `ketens/plan.mjs:67` |
| Het eigen portaal | Links in signalen naar `portal.dztechnologies.dev` | `regels/kern.mjs:90`, `regels/kern.mjs:116` |

## Claude (MCP)

| Tool | Route | Vindplaats |
|---|---|---|
| `ketenstappen_lezen` | `GET /api/ketens?stand=klaar&sinds=…` | `mcp-tools.mjs:276-279` |

`GET /api/regels` is volgens het commentaar voor Claude bedoeld (`regels/routes.mjs:103`); een tool die hem aanroept is niet gevonden (`inventaris/mcp-tools.md`).
