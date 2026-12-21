# MCP-65 facturen_lezen: de factuurconcepten

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de factuurconcepten in het portaal met hun waarschuwingen.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.factuur` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1505-mcp-factuur.sql:5-6`). De stand in productie is `[onbekend]`.
- **Wie:** alleen de eigenaar: niet het agent-account, met `cc.eigenaar` en met het e-mailadres dat hard in de code staat (`isEigenaar`, `urenmcp/mcp.mjs:80-81`, `urenmcp/mcp.mjs:78`; adres niet overgenomen).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `facturen_lezen` (`urenmcp/mcp.mjs:1475-1478`), functie `facturenLezen` (`urenmcp/mcp.mjs:647-653`); roept `GET /api/facturen` aan (`urenmcp/mcp.mjs:649`, `facturen.mjs:260`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Alleen facturen met de status `concept`; hooguit 50, met `meer` (`urenmcp/mcp.mjs:650-652`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:755`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `facturenLezen` | `urenmcp/mcp.mjs:647` |
