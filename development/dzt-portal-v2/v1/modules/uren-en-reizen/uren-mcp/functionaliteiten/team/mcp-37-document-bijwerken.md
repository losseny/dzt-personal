# MCP-37 document_bijwerken: status, versie of titel van een document

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude wijzigt de status, de versie of de titel van een gekoppeld document.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `document_bijwerken` (`urenmcp/mcp.mjs:1289-1292`), functie `documentBijwerken` (`urenmcp/mcp.mjs:811-816`); roept `PUT /api/projectdocument/:id` aan met `viaClaude: true` (`urenmcp/mcp.mjs:815`, `documenten/routes.mjs:103`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:813`) `id` en `row_version` zijn verplicht in het schema (`urenmcp/mcp.mjs:1291`). De actie loopt door `schrijf` zonder `opdracht_id`; audit `mcp.document_bijwerken` (`urenmcp/mcp.mjs:814`).
- **Gegevens:** schrijft `audit_event`; de wijziging doet de route.
- **Toets:** `urenmcp/toets.mjs:537-538`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentBijwerken` | `urenmcp/mcp.mjs:811` |
