# MCP-17 takenlijst_afvinken: een regel van je takenlijst op klaar zetten

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet één regel van de takenlijst op klaar, met de verwijzing uit `takenlijst_lezen`.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `takenlijst_afvinken` (`urenmcp/mcp.mjs:1131-1135`), functie `takenlijstKlaar` (`urenmcp/mcp.mjs:656-659`); roept `POST /api/takenlijst` aan met `actie: 'klaar'` (`urenmcp/mcp.mjs:658`, `vandaag/takenlijst.mjs:64`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). `ref` is 3 tot 60 tekens; `gedaan` is optioneel, 3 tot 2000 tekens (`urenmcp/mcp.mjs:1134`). De actie loopt door `schrijf` zonder `opdracht_id`: plafond en audit `mcp.takenlijst_afvinken` met de `ref` in de details (`urenmcp/mcp.mjs:658`). De beschrijving van de tool zegt dat het alleen op het woord van de gebruiker mag (`urenmcp/mcp.mjs:1132-1133`); de code dwingt dat niet af.
- **Gegevens:** schrijft `audit_event`; de rest via de route.
- **Toets:** `urenmcp/toets.mjs:350-351`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `takenlijstKlaar` | `urenmcp/mcp.mjs:656` |
| `'POST /api/takenlijst'` | `vandaag/takenlijst.mjs:64` |
