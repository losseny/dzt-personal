# MCP-29 po_lezen: de inkooporders van een project

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de inkooporders van een project en de open inkooptaken waarop nog een inkooporder kan.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`). Niet de rol stagiair (`urenmcp/mcp.mjs:905`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `po_lezen` (`urenmcp/mcp.mjs:1226-1230`), functie `poLezen` (`urenmcp/mcp.mjs:903-911`); roept `GET /api/inkooporders/:id` aan (`urenmcp/mcp.mjs:907`, `inkooporder/inkooporder.mjs:129`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Per inkooporder een vaste veldenlijst zonder bedragen; het adres van de PDF krijgt de host van het portaal ervoor (`urenmcp/mcp.mjs:908-910`).
- **Gegevens:** geen eigen SQL; via de route.
- **Toets:** alleen de naam in de lijst van `tools/list` (`urenmcp/toets.mjs:193`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poLezen` | `urenmcp/mcp.mjs:903` |
