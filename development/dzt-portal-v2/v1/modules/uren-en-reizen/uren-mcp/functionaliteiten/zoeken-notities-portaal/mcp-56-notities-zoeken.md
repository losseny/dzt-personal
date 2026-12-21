# MCP-56 notities_zoeken: zoeken in je notities

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt in de notities die de collega in het portaal ziet.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.notities` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `notitie.schrijven` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `notities_zoeken` (`urenmcp/mcp.mjs:1428-1431`), functie `notitiesZoeken` (`urenmcp/mcp.mjs:474-482`); roept `GET /api/notities` aan (`urenmcp/mcp.mjs:479`, `notities.mjs:90`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De zoekterm gaat tot 100 tekens door (`urenmcp/mcp.mjs:477`). Hooguit 30 notities, met `meer`; per notitie een vaste veldenlijst met het begin van de tekst (`urenmcp/mcp.mjs:480-481`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:697-700`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitiesZoeken` | `urenmcp/mcp.mjs:474` |
