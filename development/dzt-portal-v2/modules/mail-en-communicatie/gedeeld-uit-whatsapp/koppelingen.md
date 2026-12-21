# Gedeeld uit WhatsApp: koppelingen

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat deze module ervan gebruikt of eraan geeft | Vindplaats |
|---|---|---|
| `service` (tickets) | `maakTicket` en de query `TEAM` voor Maak ticket; het ticket met bron `deel` komt in Werk terecht | `deel/routes.mjs:18`, `deel/routes.mjs:118-120`, `werk/routes.mjs:36`, `werk/routes.mjs:94-109` |
| `werk-scherm` | Het scherm `#gedeeld`, het kaartje bij Mijn werk, de router, de ontvangst van het Android-deelmenu, het manifest met `share_target` en de wachtrij (`OFFLINE`) staan in de bestanden van de Werk-app | `werk/scherm.js:923-995`, `werk/scherm.js:4970-4983`, `werk/scherm.js:4995-5006`, `werk/offline.js:34`, `werk/offline.js:308`, `werk/werk.webmanifest:16-20` |
| De schakelaars van Werk (`werk/spiegel.mjs`) | `WERK_VLAG` en `SCHRIJVER_VLAG` bepalen of Maak ticket kan | `deel/routes.mjs:19`, `deel/routes.mjs:113` |
| `locatie` (aanwezigheid, het seintje) | `sleutelHash` voor de toestelsleutel; de eigen tabel `locatie_toestel` opent deze route niet | `deel/routes.mjs:17`, `locatie/kern.mjs:58`, `deel/toets.mjs:67` |
| De idee-recorder (`idee/`) | Zelfde patroon van een route vóór de identiteit met een eigen sleutel; `idee_toestel` opent deze route niet | `server.mjs:1453-1458`, `deel/toets.mjs:66` |
| Kantoor (`kantoor/`) | `jsonUit` voor het lezen van het modelantwoord; `vraagClaudeStroom` voor de aanroep van het model | `deel/kern.mjs:6`, `server.mjs:193`, `server.mjs:2308` |
| Achtergrondtaken (`achtergrond.mjs`) | `elke`, `wek`, `wekNa` en de soort `ai` in `SOORT` | `deel/routes.mjs:15`, `achtergrond.mjs:40`, `achtergrond.mjs:249`, `achtergrond.mjs:255` |
| Hulp (`hulp.mjs`) | `audit`, `eis`, `isId`, `mag`, `vlag` | `deel/routes.mjs:16`, `deel/kern.mjs:5` |
| `uitrol-en-bewaking` (`scripts/`) | `scripts/deel.mjs` beheert de toestelsleutels (DEL-11) | `scripts/deel.mjs`, `package.json:149` |
| `projectnotities` (ronde `projectnotitie`) | Zelfde opzet: herstart naar `wacht`, wekken door de route, vangnet van 2 minuten | `server.mjs:2296-2304` |
| `content` | De pagina `/content#gedeeld` is een ander onderdeel met dezelfde naam (een gedeeld bestand via de servicewerker van Command), geen deel van deze module | `sw.js:30-35`, `content/scherm.js:298` |

Andersom gebruikt geen andere module de routes of tabellen van deze module, voor zover het zoeken op `deelbericht`, `deel_toestel` en `/api/gedeeld` laat zien.

## Extern

| Partij | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Het model (via `vraagClaudeStroom`) | De gedeelde tekst en de namen en ids van alle actieve klanten | Een voorstel als JSON | `deel/routes.mjs:64-65`, `deel/kern.mjs:32-46`, `server.mjs:2308` |
| De iPhone (opdracht Naar DZT) | Antwoord `{ ok: true }` of een fout | De tekst met de toestelsleutel | `server.mjs:1461-1463`, `docs/deel-iphone.md:49-63` `[alleen documentatie]` voor de opdracht |
| Cloudflare Access | Volgens de handleiding loopt `POST /api/deel` langs Access met een service token; per bericht een regel in het Access-log | | `docs/deel-iphone.md:22-31`, `docs/deel-iphone.md:102` `[alleen documentatie]` |
| WhatsApp | Geen koppeling | | `migraties/1152-deel.sql:3`, `docs/deel-iphone.md:13` |

## Claude (MCP)

Geen MCP-tool van deze module gevonden: zoeken op `gedeeld` en `deel` in [inventaris/mcp-tools.md](../../../inventaris/mcp-tools.md) geeft niets. Het agent-account kan de routes niet gebruiken (`deel/routes.mjs:81`).
