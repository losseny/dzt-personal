# MCP-53 klant_kaart: de klantkaart van het portaal

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de klantkaart: contactpersonen, locaties, projecten, rapporten en open werk.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.klanten` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `klant_kaart` (`urenmcp/mcp.mjs:1406-1411`), functie `klantKaart` (`urenmcp/mcp.mjs:441-446`); roept `GET /api/werkklant/:id` aan (`urenmcp/mcp.mjs:444`, `klanten/team.mjs:110`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De klant wordt gevonden met `klantId` (`urenmcp/mcp.mjs:443`, `urenmcp/mcp.mjs:178-190`). De velden `soorten` en `alles` gaan niet mee; `geen_contract` wordt `let_op` (`urenmcp/mcp.mjs:444-445`). Dat er geen bedragen, facturen of mail in staan, zegt de beschrijving (`urenmcp/mcp.mjs:1408`); de veldenlijst is die van de route.
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:634-640`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantKaart` | `urenmcp/mcp.mjs:441` |
