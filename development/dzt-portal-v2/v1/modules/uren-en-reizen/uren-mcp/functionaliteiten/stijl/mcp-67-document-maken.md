# MCP-67 document_maken: een document in de huisstijl

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude levert de inhoud van een rapport, roadmap, voorstel, technisch document of notitie in blokken. De server doet de opmaak, maakt de PDF en kijkt die na.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.stijl` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1340-mcp-stijl.sql:36-37`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude. Het antwoord geeft een adres van de PDF op de host van het portaal (`urenmcp/mcp.mjs:1041`).
- **Routes, functie of taak:** tool `document_maken` (`urenmcp/mcp.mjs:1486-1511`), functie `documentMaken` (`urenmcp/mcp.mjs:1035-1045`); roept `POST /api/stijldocumenten` aan (`urenmcp/mcp.mjs:1040`, `huisstijl/routes.mjs:98`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De klant is optioneel en wordt gezocht met `klantVan` (`urenmcp/mcp.mjs:1037`). De aanroep geeft altijd `via_claude: true` mee (`urenmcp/mcp.mjs:1038`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.document_maken` met de versie en of de controle groen is (`urenmcp/mcp.mjs:1039`). Het antwoord zegt `groen` of `rood` met de punten en een `let_op` die per uitkomst verschilt (`urenmcp/mcp.mjs:1041-1044`). Grenzen in het schema: 1 tot 30 secties, per sectie 1 tot 60 blokken, 2 tot 4 cijfers, titel 3 tot 120 tekens (`urenmcp/mcp.mjs:1492-1507`). De grens van 30 per dag en de inhoudsregels per lezer staan in de beschrijving (`urenmcp/mcp.mjs:1487-1491`) en horen bij de route.
- **Gegevens:** schrijft `audit_event` en `command_receipt`; het document (`stijl_document`) schrijft de route.
- **Toets:** `huisstijl/toets.mjs:215-256`.
- **Zekerheid:** `[gecontroleerd]` voor de tool.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentMaken` | `urenmcp/mcp.mjs:1035` |
| het schema | `urenmcp/mcp.mjs:1492-1510` |
