# Notities: toetsen

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | Notities: uuid van het toestel, versies, conflicten, privé, weghalen (`toets.mjs:2290-2329`); dynamische notities: klant, de AI-check met een nep-model, vragen en antwoorden, todo's, Voorbereiden, het todo-besluit (`toets.mjs:2330-2373`); klantdossier: zelf invullen, de ronde, Ja, Nee en Later, mailvoorstellen, push, de vlag uit (`toets.mjs:2374-2438`); elk uur naar Kleine to-do's en de dossierpagina met een nep-Notion (`toets.mjs:2439-2514`); de Notion-kopie met een nep-Notion en `/api/notionnotities` met en zonder recht (`toets.mjs:2518-2561`); de MCP-tools (`toets.mjs:2709`) |
| `toets-notitiefoto.mjs` | ja (`package.json:18`); los `npm run toets:notitiefoto` (`package.json:65`) | `keurFoto` (`toets-notitiefoto.mjs:5-9`); de route met een nep-model: alleen de eigenaar, nooit het agent-account, alleen jpg, png of webp, hooguit 5 MB, zonder model 404, onleesbaar 422, modelfout 502 (`toets-notitiefoto.mjs:11-27`); zonder database |
| `stemnotitie/toets.mjs` | ja | De routes van notities bij een ingesproken notitie en de selectie van de Notion-kopie (`stemnotitie/toets.mjs:130-143`) |
| `verslag/toets.mjs` | ja | Gebruikt `maakNotitieRoutes` (`verslag/toets.mjs:65`, `verslag/toets.mjs:152`) |
| `wispr/toets.mjs` | ja | `dossierRonde` met een nep-model (`wispr/toets.mjs:28`, `wispr/toets.mjs:110`) |
| `urenmcp/toets.mjs` | ja | De vlag `mcp.notities` (`urenmcp/toets.mjs:763-765`) |

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: de schermen in een browser (`app.js`, `portaal/portaal.js`), de wachtrij en de offline kopie in Command, de achtergrondtaken `notitie-dossier` en `dossier-notion` als taak, de foto met het echte model, de projectherkenning zelf. `toets.mjs` toetst de AI-check (`notitieRonde`) en de Notion-kopie (`syncNotionNotities`), die de server niet aanroept. De toetsbestanden zijn niet regel voor regel gelezen; wat een blok precies beweert, is `[onbekend]`.
