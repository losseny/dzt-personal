# MCP-55 dzt_zoeken: zoeken in heel DZT

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt tegelijk in de modules die het team in het portaal ziet en krijgt per module de treffers met een link.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.zoeken` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:6`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `dzt_zoeken` (`urenmcp/mcp.mjs:1421-1425`), functie `zoeken` (`urenmcp/mcp.mjs:466-471`); roept `GET /api/zoek` aan (`urenmcp/mcp.mjs:470`, `zoek/zoek.mjs:214`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De zoekterm heeft minstens twee tekens (`urenmcp/mcp.mjs:469`). De aanroep zet altijd `team=1` (`urenmcp/mcp.mjs:470`). `module` is één van de waarden van `MODULES` uit `zoek/zoek.mjs` (`urenmcp/mcp.mjs:55`, `urenmcp/mcp.mjs:1424`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:684-690`.
- **Zekerheid:** `[gecontroleerd]`; wat `team=1` in de route uitsluit, is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zoeken` | `urenmcp/mcp.mjs:466` |
