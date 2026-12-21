# Chat en teambord: koppelingen

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module gebruikt of wat de ander gebruikt | Vindplaats |
|---|---|---|
| `zoeken-en-inbox` | De trigger schrijft regels in `inbox` (soort `chat` en `genoemd`) met `inbox_meld`, `inbox_genoemd`, `inbox_naam`; de chat zet ze op gelezen. Het venster van de inbox en het berichtencentrum tonen chatgesprekken (`GET /api/chat`) en de teller voor het chat-icoon | `migraties/1207-chat-noemen.sql:6-21`, `migraties/1080-inbox.sql:25-34`, `chat/routes.mjs:223-226`, `chat/routes.mjs:264-265`, `inbox/inbox.js:56-60`, `inbox/inbox.js:96`, `inbox/inbox.js:285-344` |
| `profiel-en-team` | Het teambord gebruikt `leesTeamVandaag` (wie, agenda van vandaag, gemeten plek), `standVan` en `buitenWerktijd` uit `kantoorscherm/` en `maandagVan`, `zakelijkeAfspraken` uit `team/jedag.mjs`. De tegels staan op het scherm Team naast de profielen (`GET /api/profielen`) en het blok Waar ben je. `wieiswaar/routes.mjs:15` volgt de regel K1 van het teambord voor de stagiair | `teambord/routes.mjs:18-20`, `teambord/routes.mjs:162`, `portaal/portaal.js:1413`, `portaal/portaal.js:1446-1447`, `wieiswaar/routes.mjs:15` |
| `home` | Het scherm Team en de doorverwijzing van `portaal#chat` staan in `portaal/portaal.js`; de knop Vraag door bij feedback maakt een chatgesprek en plaatst een bericht | `portaal/portaal.js:2788`, `portaal/portaal.js:1653-1663` |
| Werk (tickets, projecten, supportdienst) | De Werk-schil toont het scherm Chat. De Morning sync leest het open werk (`leesOpenWerk`, `isOver`, `werkHref`) en de stand per project (`standenVan`). De Morning sync toont ook de supportdienst (`GET /api/supportdienst`). De escalatie van support kijkt of de verantwoordelijke Afwezig staat in `teambord_modus` | `werk/scherm.js:4455-4770`, `teambord/routes.mjs:22-23`, `portaal/portaal.js:1422-1429`, `werk/escalatie.mjs:75-80` |
| Uren | "Bezig met" leest `timer` en `project` | `teambord/routes.mjs:166` |
| To-do's (`mail/todo-db.mjs`) | De Morning sync telt de eigen to-do's van de eigenaar uit `todo` met `TODO_VLAG` | `teambord/routes.mjs:25`, `teambord/routes.mjs:191-194` |
| Leren | `plus` (datum plus dagen) | `teambord/routes.mjs:24`, `teambord/routes.mjs:180` |
| Fit (alleen de hulpfunctie) | `isFitEigenaar` voor de leesroute van Claude | `chat/routes.mjs:8`, `chat/routes.mjs:77` |
| Privacyfilter | `filterStap` en `filterStand` voor de leesroute van Claude | `chat/routes.mjs:9`, `chat/routes.mjs:252-254` |
| Push (`push.mjs`) | `stuurPush` en `stilUur` voor Dringend en de samenvatting; de toestellen in `push_toestel` met `werk` | `teambord/routes.mjs:21`, `teambord/routes.mjs:139-146`, `teambord/routes.mjs:229-235` |
| De schil (`dzt-schil.js`) | Chat in het menu, de teller en het chat-icoon, op `teambord` uit `/api/ik` | `dzt-schil.js:684`, `dzt-schil.js:719-729`, `dzt-schil.js:985-1005`, `server.mjs:667` |
| Platform (`server.mjs`, `hulp.mjs`) | Aanmaak van de routes, paden per host en rol, de ronde; `audit`, `eis`, `isId`, `vlag`, `inKring`, `KRING_SQL` | `server.mjs:146-147`, `server.mjs:652`, `server.mjs:1028-1029`, `server.mjs:2131`, `chat/routes.mjs:7`, `teambord/routes.mjs:17` |
| Proefgegevens (`scripts/proef.mjs`) | Zet het teambord aan en maakt chatgesprekken voor een proef | `scripts/proef.mjs:154-160`, `scripts/proef.mjs:966-970` |

## Extern

| Wat | Wat erheen gaat en wat terugkomt | Vindplaats |
|---|---|---|
| Google Agenda (via de functie `agenda` die `server.mjs` meegeeft) | Leest de items van vandaag of de week per collega voor focus, plek en afspraken; niets terug naar Google | `server.mjs:652`, `teambord/routes.mjs:120`, `teambord/routes.mjs:184` |
| Web Push (via `stuurPush`) | Titel `DZT Chat`, een vaste regel en een link naar `/werk#chat`; antwoord `aangenomen`, `verlopen` of een andere stand | `teambord/routes.mjs:143-146`, `teambord/routes.mjs:232-235` |
| De browser van de collega (WebRTC) | Bij scherm delen gaat het beeld rechtstreeks tussen de twee browsers, zonder STUN- of TURN-server; de server geeft alleen signalen door | `werk/scherm.js:4693-4696`, `werk/scherm.js:4749` |

## Claude (MCP)

| Tool | Wat | Waar geregistreerd | Vindplaats |
|---|---|---|---|
| `chat_groepen` | De koppelbare groepen waar de eigenaar in zit, via `GET /api/chatkoppeling` | alleen de lokale stdio-MCP (`mcp.mjs:274`, `chat: true`) | `mcp-tools.mjs:618-626` |
| `chat_lezen` | De berichten van één koppelbare groep, via `GET /api/chatkoppeling/:id` | idem | `mcp-tools.mjs:627-640` |

Er is geen schrijftool (`mcp-tools.mjs:615`). In `mcp-http.mjs` komt "chat" niet voor. Zie CHT-16.
