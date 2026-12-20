# MCP-16 takenlijst_lezen: je takenlijst

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de takenlijst van de collega zoals het portaal die toont: open tickets, projecttaken en dev-items onder elkaar, elk met een verwijzing.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `takenlijst_lezen` (`urenmcp/mcp.mjs:1126-1130`), functie `takenlijst` (`urenmcp/mcp.mjs:655`); roept `GET /api/takenlijst` aan (`vandaag/takenlijst.mjs:57`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De tool geeft het antwoord van de route ongewijzigd door (`urenmcp/mcp.mjs:655`).
- **Gegevens:** geen eigen SQL; via de route.
- **Toets:** `urenmcp/toets.mjs:348` (blok "de takenlijst").
- **Zekerheid:** `[gecontroleerd]`; de route is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `takenlijst` | `urenmcp/mcp.mjs:655` |
| `'GET /api/takenlijst'` | `vandaag/takenlijst.mjs:57` |
