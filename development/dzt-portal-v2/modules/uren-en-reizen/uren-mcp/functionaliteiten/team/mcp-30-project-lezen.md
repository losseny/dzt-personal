# MCP-30 project_lezen: een project volledig lezen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest één project met zijn velden, fases, team, blokkades, de laatste logregels, de gekoppelde documenten en de offertes zonder bedragen.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `project_lezen` (`urenmcp/mcp.mjs:1235-1239`), functie `projectLezen` (`urenmcp/mcp.mjs:702-714`); roept `GET /api/werkprojecten/:id` aan (`urenmcp/mcp.mjs:706`, `werk/projecten.mjs:336`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:704`) Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Per fase het aantal open taken (status niet `klaar`) (`urenmcp/mcp.mjs:709`). Een logregel is tot 2000 tekens (`urenmcp/mcp.mjs:710`). Van een offerte komen alleen nummer, versie, titel, status en datum mee (`urenmcp/mcp.mjs:712-713`). `let_op` bij een klant zonder servicecontract (`urenmcp/mcp.mjs:707`). Het antwoord gaat door `doeKort` (`urenmcp/mcp.mjs:1239`).
- **Gegevens:** geen eigen SQL; via de route.
- **Toets:** `urenmcp/toets.mjs:545-546`, `urenmcp/toets.mjs:562` (blok "project lezen, bijwerken en het projectlog").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectLezen` | `urenmcp/mcp.mjs:702` |
| `projectVan` | `urenmcp/mcp.mjs:265` |
