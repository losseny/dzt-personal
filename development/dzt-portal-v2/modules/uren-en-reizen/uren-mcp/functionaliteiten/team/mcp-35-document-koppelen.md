# MCP-35 document_koppelen: een Drive-document aan een project hangen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude koppelt een document uit Google Drive aan een project, optioneel aan een taak of ticket van dat project.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `document_koppelen` (`urenmcp/mcp.mjs:1277-1284`), functie `documentKoppelen` (`urenmcp/mcp.mjs:795-802`); roept `POST /api/projectdocumenten/:id` aan met `viaClaude: true` (`urenmcp/mcp.mjs:801`, `documenten/routes.mjs:74`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:797`) Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Zonder `bron` wordt de bron `claude` (`urenmcp/mcp.mjs:799`). `url` begint met `https://`; `soort` en `status` zijn vaste lijsten (`urenmcp/mcp.mjs:1231`, `urenmcp/mcp.mjs:1274`, `urenmcp/mcp.mjs:1281-1283`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.document_koppelen` (`urenmcp/mcp.mjs:800`). Dat alleen links naar Google mogen en dat een tweede koppeling het bestaande record bijwerkt, zegt de beschrijving (`urenmcp/mcp.mjs:1279`); dat keurt de route.
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de koppeling schrijft de route.
- **Toets:** `urenmcp/toets.mjs:530-539` (blok "documenten via Claude").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentKoppelen` | `urenmcp/mcp.mjs:795` |
