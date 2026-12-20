# SRV-08 De host van de team-MCP

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de twee adressen van de team-MCP bestaat alleen het MCP-eindpunt. De server keurt daar zelf de identiteit en geeft het verzoek door aan de MCP-laag.
- **Stand in v1:** aan; zonder `urenmcp_aud` in `config.json` geeft `maakWie` `onbereikbaar` en antwoordt de server 503 (`server.mjs:433`, `server.mjs:1297`).
- **Wie:** iemand met een geldige Access-JWT van de Access-app van de MCP en een actief account.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /mcp` en `POST /` op `URENMCP` en `URENMCP_OUD`, buiten de routetabel (`server.mjs:1294-1302`); `urenMcpMag` (`server.mjs:275`); `maakUrenMcpHttp` met `maakUrenTools` (`server.mjs:1276`).
- **Regels:**
  - Deze controle staat voor al het andere: ook health, lettertypen en schil bestaan hier niet (`server.mjs:1293`).
  - Een andere methode op `/mcp` of `/` geeft 405; elk ander pad 404 (`server.mjs:1295`).
  - Zonder e-mail 401 of 503; zonder actief account 403 (`server.mjs:1297-1299`).
  - Het tweede slot van de eigenaar wordt toegepast: de MCP krijgt `eigenaarSlot.poort(...).ik` (`server.mjs:1300-1301`).
  - De tools roepen de routes in het proces aan via `intern` (`server.mjs:1276`).
- **Gegevens:** via `gebruiker()` (SRV-10).
- **Toets:** `urenmcp/toets.mjs` (module uren-mcp, in de keten: `package.json:18`).
- **Zekerheid:** `[gecontroleerd]` voor het deel in `server.mjs`. De MCP-laag zelf (`urenmcp/`) hoort bij module uren-mcp.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isMcpHost`, `urenMcpMag` | `server.mjs:274-275` |
| Afhandeling op de MCP-host | `server.mjs:1294-1302` |
| `urenMcp` | `server.mjs:1276` |
