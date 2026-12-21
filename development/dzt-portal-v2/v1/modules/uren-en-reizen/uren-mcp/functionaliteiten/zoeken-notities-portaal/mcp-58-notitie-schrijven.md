# MCP-58 notitie_schrijven: een nieuwe notitie

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt een nieuwe notitie, gedeeld met het team of privé.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.notities` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `notitie.schrijven` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `notitie_schrijven` (`urenmcp/mcp.mjs:1436-1440`), functie `notitieSchrijven` (`urenmcp/mcp.mjs:491-497`); roept `POST /api/notities` aan (`urenmcp/mcp.mjs:495`, `notities.mjs:265`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De `uuid` van de notitie is de `opdracht_id`, of een nieuwe willekeurige UUID als die ontbreekt (`urenmcp/mcp.mjs:493`). `prive` is alleen waar als het letterlijk `true` is (`urenmcp/mcp.mjs:493`). De actie loopt door `schrijf`; audit `mcp.notitie_schrijven` met `prive` en of de notitie al bestond (`urenmcp/mcp.mjs:494`). Titel 1 tot 200 tekens, tekst tot 100.000 (`urenmcp/mcp.mjs:1439`).
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de notitie schrijft de route.
- **Toets:** `urenmcp/toets.mjs:694-695`, `urenmcp/toets.mjs:706`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieSchrijven` | `urenmcp/mcp.mjs:491` |
