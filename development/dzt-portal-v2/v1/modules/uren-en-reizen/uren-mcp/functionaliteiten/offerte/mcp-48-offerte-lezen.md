# MCP-48 offerte_lezen: je eigen conceptofferte terugzien

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de lijst van de eigen concepten die via Claude zijn opgesteld, of één zo'n concept in detail.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.offerte` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `offerte.schrijven` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `offerte_lezen` (`urenmcp/mcp.mjs:1377-1382`), functie `offerteLezen` (`urenmcp/mcp.mjs:998-1005`); roept `GET /api/conceptoffertes` en `GET /api/conceptoffertes/:id` aan (`urenmcp/mcp.mjs:1000-1001`, `sales.mjs:1123`, `sales.mjs:1130`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Zonder `offerte`: de lijst van de route met een vaste uitleg (`urenmcp/mcp.mjs:1000`). Met `offerte` (id of nummer): alleen als het in de eigen lijst staat, anders 404 (`urenmcp/mcp.mjs:1001`, `urenmcp/mcp.mjs:250-256`). Het adres van de PDF krijgt de host van het portaal ervoor (`urenmcp/mcp.mjs:1002`). In `let_op` staat een voornaam hard (`urenmcp/mcp.mjs:1003-1004`, namen niet overgenomen).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:490-506`, `urenmcp/toets.mjs:521`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerteLezen` | `urenmcp/mcp.mjs:998` |
| `eigenConcept` | `urenmcp/mcp.mjs:250` |
