# MCP-24 project_taken: de projecten of de taken van één project

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Zonder project leest Claude de lijst van projecten met fase en blokkades. Met een project leest hij alle taken per fase.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `project_taken` (`urenmcp/mcp.mjs:1179-1185`), functie `projectTaken` (`urenmcp/mcp.mjs:817-830`); roept `GET /api/werkprojecten` of `GET /api/werkprojecten/:id` aan (`urenmcp/mcp.mjs:821`, `urenmcp/mcp.mjs:826`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:819`) Zonder project geldt het filter `lopend`, of `mijn`, `wacht` of `afgerond` (`urenmcp/mcp.mjs:821`, `urenmcp/mcp.mjs:1184`). Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Per taak een vaste veldenlijst; de status `todo` heet in het antwoord `open` en de prioriteit is een woord (`taakUit`, `urenmcp/mcp.mjs:307-309`, `urenmcp/mcp.mjs:114-115`).
- **Gegevens:** geen eigen SQL; via de routes.
- **Toets:** `urenmcp/toets.mjs:292`, `urenmcp/toets.mjs:297` (blok "projecten en projecttaken").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectTaken` | `urenmcp/mcp.mjs:817` |
| `projectVan` | `urenmcp/mcp.mjs:265` |
| `taakUit` | `urenmcp/mcp.mjs:307` |
