# LRN-37 De voortgang voor de koppeling en het scherm-blok

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een leesroute met de voortgang per stagiair zonder inhoud van inleveringen en zonder reflectie, plus de losse opdrachten met de antwoorden naast de antwoordrichting. Voor de MCP-tool `learning_status`, het scherm-blok `learning`, de watchtower van Team en het agent-account.
- **Stand in v1:** achter de flag `learning` `[gecontroleerd]`.
- **Wie:** de eigenaar, wie begeleidt of wie losse opdrachten keurt (`learning/routes.mjs:338`); het agent-account mag alleen deze route (`server.mjs:385`).
- **Schermen:** geen eigen scherm; het blok `learning` in het scherm-kanaal (`scherm/kern.mjs:34`, module Assistent en gesprek); de tab Team (`team/jedag.mjs:167`, module Profiel en team).
- **Routes, functie of taak:** `GET /api/learningstatus` (`learning/routes.mjs:336-342`); MCP-tool `learning_status` (`mcp-tools.mjs:416`); `learningStatus` voor Je dag (`server.mjs:642`).
- **Regels:** `status` zonder `detail`: geen dagplan, geen tekst, link of checklist van inleveringen, van de vijf vragen alleen de tellers (`learning/routes.mjs:174-179`). Met `?alleen=opdrachten` geen stagiairs (`learning/routes.mjs:340`).
- **Gegevens:** leest de tabellen van LRN-05.
- **Toets:** `learning/toets.mjs:507` (de agent), `learning/toets.mjs:856` (het scherm-blok en de MCP-tool).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningstatus'` | `learning/routes.mjs:336` |
| `AGENT_ROUTES` | `server.mjs:385` |
| `learning_status` | `mcp-tools.mjs:416` |
