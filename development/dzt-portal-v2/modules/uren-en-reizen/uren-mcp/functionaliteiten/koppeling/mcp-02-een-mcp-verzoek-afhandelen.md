# MCP-02 Een MCP-verzoek afhandelen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Elk verzoek van Claude krijgt een eigen, verse MCP-server met de tools van deze ene gebruiker. Er is geen sessie tussen twee verzoeken.
- **Stand in v1:** aan; geen flag in `maakUrenMcpHttp` zelf (`urenmcp/mcp.mjs:1526-1555`). De tools weigeren als `uren.mcp` uit staat (zie MCP-04).
- **Wie:** elke gebruiker die door de aanmelding van MCP-01 komt.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakUrenMcpHttp` (`urenmcp/mcp.mjs:1526`), gemaakt in `server.mjs:1276` en aangeroepen in `server.mjs:1301`.
- **Regels:** Het verzoek moet `content-type: application/json` hebben, anders 415 (`urenmcp/mcp.mjs:1531`). Per gebruiker hooguit `max = 120` verzoeken per `venster = 600_000` milliseconden; daarboven 429. De telling staat in een `Map` in het geheugen van het proces (`urenmcp/mcp.mjs:1526-1527`, `urenmcp/mcp.mjs:1532-1535`). De koppen `authorization`, `cookie`, `cf-access-client-secret`, `cf-access-jwt-assertion` en `cf-access-token` worden van het verzoek gehaald voordat de SDK en de tools het zien (`urenmcp/mcp.mjs:87`, `urenmcp/mcp.mjs:1536`). De inhoud is hooguit 1.048.576 bytes, anders 413 (`urenmcp/mcp.mjs:1538`). Ongeldige JSON geeft 400 (`urenmcp/mcp.mjs:1540`). In het log komen het id van de gebruiker, de MCP-methode en de naam van de tool; geen argumenten en geen antwoorden (`urenmcp/mcp.mjs:1541`, `urenmcp/mcp.mjs:88`). Per verzoek: `tools.groepen(ik)`, een nieuwe `McpServer` met de naam `DZT` en versie `2.0.0`, de uren-tools en de tools van de groepen (`urenmcp/mcp.mjs:1542-1545`). Het transport is `StreamableHTTPServerTransport` zonder sessie-id en met een JSON-antwoord (`urenmcp/mcp.mjs:1546`). Sluit de verbinding, dan sluiten transport en server (`urenmcp/mcp.mjs:1547`). Een fout buiten de tools geeft 500 met `serverfout`; in het log staat alleen de foutcode (`urenmcp/mcp.mjs:1550-1553`).
- **Gegevens:** leest `feature_flag` via `groepen` (`urenmcp/mcp.mjs:422`).
- **Toets:** `urenmcp/toets.mjs:74-77` (415) en `urenmcp/toets.mjs:79-82` (initialize en `tools/list`). De grens van 120 verzoeken komt alleen voor in een commentaar (`urenmcp/toets.mjs:564`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakUrenMcpHttp` | `urenmcp/mcp.mjs:1526` |
| `WEG` | `urenmcp/mcp.mjs:87` |
| `log` | `urenmcp/mcp.mjs:88` |
| aanmaak in de server | `server.mjs:1276` |
