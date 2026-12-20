# MCP-20 werk_bijwerken: een ticket of projecttaak bijwerken

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet de status, de toewijzing, de prioriteit of de deadline van een ticket of projecttaak. Bij een ticket ook de klant en de velden van het Dev-bord.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`). Wat een stagiair of een ander zonder `werk.gebruiken` mag wijzigen, keurt de route.
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `werk_bijwerken` (`urenmcp/mcp.mjs:1146-1161`), functie `werkBijwerken` (`urenmcp/mcp.mjs:568-582`); roept `PUT /api/werk/:id` of `PUT /api/projectstappen/:id` aan (`urenmcp/mcp.mjs:581`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). `row_version` is verplicht (`urenmcp/mcp.mjs:570`). Bij een projecttaak gaan alleen `status`, `toegewezen_aan`, `prioriteit` en `deadline` mee; bij een ticket ook `wacht_op`, `product`, `repo`, `link` en `soort` (`urenmcp/mcp.mjs:572`). `klant` kan alleen bij een ticket (`urenmcp/mcp.mjs:576`). Een naam moet op precies één actieve klant passen; anders komt de lijst van hooguit acht namen terug als fout (`klantVan`, `urenmcp/mcp.mjs:243-249`). `null` haalt de klant weg (`urenmcp/mcp.mjs:577`). Zonder iets te wijzigen: 400 (`urenmcp/mcp.mjs:579`). De wijziging loopt door `schrijf` zonder `opdracht_id`; audit `mcp.werk_bijwerken` met de namen van de velden (`urenmcp/mcp.mjs:580`). `wacht_op` is één van vijf vaste waarden; `prioriteit` 0 tot 4; `soort` is `ticket` of `dev` (`urenmcp/mcp.mjs:1152-1160`).
- **Gegevens:** schrijft `audit_event`; de wijziging zelf doet de route.
- **Toets:** `urenmcp/toets.mjs:213-216`, `urenmcp/toets.mjs:225` (Dev-bord), `urenmcp/toets.mjs:235` (klant van een ticket).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkBijwerken` | `urenmcp/mcp.mjs:568` |
| `klantVan` | `urenmcp/mcp.mjs:243` |
| `velden` | `urenmcp/mcp.mjs:262` |
| het schema | `urenmcp/mcp.mjs:1152-1160` |
