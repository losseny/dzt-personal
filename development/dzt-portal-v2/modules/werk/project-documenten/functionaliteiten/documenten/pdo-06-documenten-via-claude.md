# PDO-06 Documenten via Claude

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** via de Team-MCP kan Claude een Drive-document koppelen, de documenten van een project lezen en status, versie of titel wijzigen.
- **Stand in v1:** aan in de MCP binnen de groep `werk` (`urenmcp/mcp.mjs:796`, `urenmcp/mcp.mjs:1277-1292`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`urenmcp/mcp.mjs:797`, `urenmcp/mcp.mjs:805`, `urenmcp/mcp.mjs:813`).
- **Schermen:** geen scherm; Claude.
- **Routes, functie of taak:** tools `document_koppelen` (`urenmcp/mcp.mjs:1277`, roept `POST /api/projectdocumenten/:id` aan met `viaClaude: true`, `urenmcp/mcp.mjs:800-801`), `project_documenten` (`urenmcp/mcp.mjs:1285`, `GET /api/projectdocumenten/:id`, `urenmcp/mcp.mjs:808`) en `document_bijwerken` (`urenmcp/mcp.mjs:1289`, `PUT /api/projectdocument/:id`, `urenmcp/mcp.mjs:815`).
- **Regels:** `document_koppelen` zet de bron op `claude` als er geen is (`urenmcp/mcp.mjs:799`) en is idempotent op `opdracht_id` via `schrijf` (`urenmcp/mcp.mjs:800`). De velden en grenzen zijn die van de route (PDO-02, PDO-03). `documenten.via_claude` wordt `true` (`documenten/routes.mjs:98`).
- **Gegevens:** zoals PDO-01 tot en met PDO-03.
- **Toets:** `urenmcp/toets.mjs:530-539`.
- **Zekerheid:** `[gecontroleerd]` voor de koppeling met de routes; de werking van `schrijf` en `intern` hoort bij de Team-MCP en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentKoppelen`, `projectDocumenten`, `documentBijwerken` | `urenmcp/mcp.mjs:795`, `urenmcp/mcp.mjs:803`, `urenmcp/mcp.mjs:811` |
