# MCP-18 werk_zoeken: tickets zoeken

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt tickets op een sleutel of op woorden. Zonder zoekterm komen de open tickets.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `werk_zoeken` (`urenmcp/mcp.mjs:1136-1140`), functie `werkZoeken` (`urenmcp/mcp.mjs:536-544`); roept `GET /api/werk` aan (`urenmcp/mcp.mjs:542`, `werk/routes.mjs:256`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Met een zoekterm is het filter `alle`, zonder `open` (`urenmcp/mcp.mjs:538`). `soort` is `ticket` of `dev` (`urenmcp/mcp.mjs:1138`). Met `product` zonder `soort` wordt de soort `dev` (`urenmcp/mcp.mjs:541`). De vier productnamen staan vast in het schema (`urenmcp/mcp.mjs:1139`, namen niet overgenomen). Hooguit 50 items terug, met `meer` als er meer zijn (`urenmcp/mcp.mjs:543`). Per item een vaste korte veldenlijst; bij een dev-item ook product, repo en link (`kortItem`, `urenmcp/mcp.mjs:260-261`).
- **Gegevens:** geen eigen SQL; via de route.
- **Toets:** `urenmcp/toets.mjs:206-207`, `urenmcp/toets.mjs:233` (zoeken op product).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkZoeken` | `urenmcp/mcp.mjs:536` |
| `kortItem` | `urenmcp/mcp.mjs:260` |
