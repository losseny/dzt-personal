# MCP-66 huisstijl_lezen: de regels van de huisstijl

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de huisstijl: de regels voor een AI, de opbouw in blokken of de volledige merkregels.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.stijl` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1340-mcp-stijl.sql:36-37`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `huisstijl_lezen` (`urenmcp/mcp.mjs:1481-1485`), functie `huisstijlLezen` (`urenmcp/mcp.mjs:1031-1034`); roept `GET /api/huisstijl` aan (`urenmcp/mcp.mjs:1033`, `huisstijl/routes.mjs:88`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). `deel` is `regels`, `blokken` of `merkspec`; zonder waarde `regels` (`urenmcp/mcp.mjs:1033`, `urenmcp/mcp.mjs:1484`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `huisstijl/toets.mjs:198-212` (niet in `urenmcp/toets.mjs`).
- **Zekerheid:** `[gecontroleerd]` voor de tool; `huisstijl/routes.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `huisstijlLezen` | `urenmcp/mcp.mjs:1031` |
