# MCP-34 project_notitie: een regel in het projectlog

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet een regel in het projectlog: een update, besluit, risico, klantcontact, mail of interne notitie.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `project_notitie` (`urenmcp/mcp.mjs:1266-1273`), functie `projectNotitie` (`urenmcp/mcp.mjs:741-748`); roept `POST /api/projectlog/:id` aan met `viaClaude: true` (`urenmcp/mcp.mjs:747`, `werk/projectlog.mjs:36`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:743`) Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Zonder `bron` wordt de bron `claude` (`urenmcp/mcp.mjs:745`). De tekst is 1 tot 20.000 tekens; de soort is één van zes waarden (`urenmcp/mcp.mjs:1269`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.project_notitie` met project, soort, `via_claude` en of de regel al bestond (`urenmcp/mcp.mjs:746`).
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de logregel schrijft de route.
- **Toets:** `urenmcp/toets.mjs:557-560`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectNotitie` | `urenmcp/mcp.mjs:741` |
