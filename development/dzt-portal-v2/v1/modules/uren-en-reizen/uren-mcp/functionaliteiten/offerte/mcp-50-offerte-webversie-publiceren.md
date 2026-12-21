# MCP-50 offerte_webversie_publiceren: stap 2 van de webofferte

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt van de geüploade zip de webversie bij het concept. De status van de offerte blijft concept.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.offerte` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `offerte.schrijven` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `offerte_webversie_publiceren` (`urenmcp/mcp.mjs:1389-1393`), functie `offerteWebPubliceren` (`urenmcp/mcp.mjs:1021-1028`); roept `POST /api/webuploads/:id/publiceer` aan (`urenmcp/mcp.mjs:1024`, `webofferte/webofferte.mjs:270`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De actie loopt door `schrijf` zonder `opdracht_id`; audit `mcp.offerte_webversie_publiceren` met het id van de webversie en of die al bestond (`urenmcp/mcp.mjs:1023`). Het antwoord geeft versie, hash, adres en `status: 'concept'` als vaste tekst (`urenmcp/mcp.mjs:1025-1027`).
- **Gegevens:** schrijft `audit_event`; de webversie schrijft de route.
- **Toets:** `urenmcp/toets.mjs:443-446`.
- **Zekerheid:** `[gecontroleerd]` voor de tool.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerteWebPubliceren` | `urenmcp/mcp.mjs:1021` |
