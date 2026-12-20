# MCP-26 taak_bijwerken: één projecttaak bijwerken of verplaatsen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude werkt één projecttaak bij op id of sleutel: alleen wat is meegegeven verandert. Een taak kan ook naar een ander project.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`). De functie zelf eist `werk.gebruiken` niet; dat doet de route (`urenmcp/mcp.mjs:870-887`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `taak_bijwerken` (`urenmcp/mcp.mjs:1199-1209`), functie `taakBijwerken` (`urenmcp/mcp.mjs:870-887`); roept `PUT /api/projectstappen/:id` aan (`urenmcp/mcp.mjs:884`, `werk/projecten.mjs:838`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Zonder `row_version` geldt de huidige uit de database (`urenmcp/mcp.mjs:884`). Met `naar_project_id` of `naar_project` verhuist de taak; tegelijk een fase kiezen kan niet: 400 (`urenmcp/mcp.mjs:876-879`). Zonder iets te wijzigen: 400 (`urenmcp/mcp.mjs:880`). Een onbekende taak: 404 (`urenmcp/mcp.mjs:883`). De daglimiet `taak_bijwerken` geldt (standaard 1000). Audit `mcp.taak_bijwerken` met de namen van de velden (`urenmcp/mcp.mjs:881`).
- **Gegevens:** leest `projectstap` en `gebruiker` (via `TEAM`); schrijft `audit_event`.
- **Toets:** `urenmcp/toets.mjs:329-345`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `taakBijwerken` | `urenmcp/mcp.mjs:870` |
| `taakVelden`, `wieVan` | `urenmcp/mcp.mjs:294`, `urenmcp/mcp.mjs:282` |
