# MCP-51 klanten_lijst: de klanten zoals het portaal ze toont

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de klantenlijst, eventueel gefilterd op een deel van de naam, de integrator of de plaats.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.klanten` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `klanten_lijst` (`urenmcp/mcp.mjs:1396-1399`), functie `klanten` (`urenmcp/mcp.mjs:430-436`); roept `GET /api/werkklanten` aan (`urenmcp/mcp.mjs:432`, `klanten/team.mjs:91`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Het filter vergelijkt zonder accenten en hoofdletters (`urenmcp/mcp.mjs:91`, `urenmcp/mcp.mjs:434`). Hooguit 50 klanten, met `meer`; het logo gaat niet mee (`urenmcp/mcp.mjs:435`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:630-633`, `urenmcp/toets.mjs:641`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klanten` | `urenmcp/mcp.mjs:430` |
