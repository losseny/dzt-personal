# MCP-31 project_bijwerken: velden van een project of een fase wijzigen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude wijzigt de leider, de streefdatum, on hold met reden, de Drive-map of de aliassen van een project. Hij kan ook een fase afronden of de streefdatum van een fase zetten.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `project_bijwerken` (`urenmcp/mcp.mjs:1240-1246`), functie `projectBijwerken` (`urenmcp/mcp.mjs:719-739`); roept `PUT /api/werkprojecten/:id`, `PUT /api/projectfases/:id` en `POST /api/projectfases/:id/af` aan (`urenmcp/mcp.mjs:731`, `urenmcp/mcp.mjs:733`, `urenmcp/mcp.mjs:736`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:721`) Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Zonder iets te wijzigen: 400 (`urenmcp/mcp.mjs:725`). Bij projectvelden is `row_version` van het project nodig (`urenmcp/mcp.mjs:726`); bij een fase `fase_id` en `fase_row_version` (`urenmcp/mcp.mjs:727`). De fase moet bij het project horen, anders 400 (`urenmcp/mcp.mjs:728`). Alles loopt in één transactie van `schrijf`: lukt een deel niet, dan verandert er niets (`urenmcp/mcp.mjs:716-717`, `urenmcp/mcp.mjs:729-738`). Na het zetten van de streefdatum van een fase leest de functie de `row_version` van de fase opnieuw voor het afronden (`urenmcp/mcp.mjs:734`). Audit `mcp.project_bijwerken` met de namen van de velden, de fase en `via_claude` (`urenmcp/mcp.mjs:729`). De tool heeft geen `opdracht_id` (`urenmcp/mcp.mjs:1243-1245`).
- **Gegevens:** leest `projectfase` (`urenmcp/mcp.mjs:728`, `urenmcp/mcp.mjs:734`); schrijft `audit_event`.
- **Toets:** `urenmcp/toets.mjs:547-556`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectBijwerken` | `urenmcp/mcp.mjs:719` |
| het schema | `urenmcp/mcp.mjs:1243-1245` |
