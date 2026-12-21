# MCP-21 werk_opmerking: een interne opmerking bij een ticket of projecttaak

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet een interne opmerking bij een ticket of een projecttaak.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `werk_opmerking` (`urenmcp/mcp.mjs:1162-1165`), functie `werkOpmerking` (`urenmcp/mcp.mjs:660-665`); roept `POST /api/werk/:id/opmerking` of `POST /api/projectstappen/:id/opmerkingen` aan (`urenmcp/mcp.mjs:664`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De tekst is 1 tot 20.000 tekens (`urenmcp/mcp.mjs:1164`). De actie loopt door `schrijf` zonder `opdracht_id`: de tool heeft geen veld daarvoor (`urenmcp/mcp.mjs:663`, `urenmcp/mcp.mjs:1164`). Audit `mcp.werk_opmerking` met het id van het bericht (`urenmcp/mcp.mjs:663`). Dat de opmerking intern blijft, zegt de beschrijving (`urenmcp/mcp.mjs:1163`); het is een eigenschap van de aangeroepen route en hier niet gecontroleerd.
- **Gegevens:** schrijft `audit_event`; het bericht schrijft de route.
- **Toets:** `urenmcp/toets.mjs:220`, `urenmcp/toets.mjs:303`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkOpmerking` | `urenmcp/mcp.mjs:660` |
| `vind` | `urenmcp/mcp.mjs:229` |
