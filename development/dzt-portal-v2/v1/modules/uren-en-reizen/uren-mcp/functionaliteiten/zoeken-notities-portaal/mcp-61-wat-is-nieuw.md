# MCP-61 wat_is_nieuw: de release notes voor het team

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest wat er in het portaal veranderd is: wat nieuw is sinds het laatste bezoek en de laatste tien releases.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.portaal` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:8`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `wat_is_nieuw` (`urenmcp/mcp.mjs:1455-1457`), functie `watIsNieuw` (`urenmcp/mcp.mjs:506-511`); roept `GET /api/releases` aan (`urenmcp/mcp.mjs:508`, `releases/releases.mjs:18`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Per release: versie, datum, titel, punten en `jouw_melding` als de route dat aangeeft (`urenmcp/mcp.mjs:509`). Van alle releases de eerste tien (`urenmcp/mcp.mjs:510`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:718`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `watIsNieuw` | `urenmcp/mcp.mjs:506` |
