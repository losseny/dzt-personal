# MCP-59 notitie_aanvullen: tekst onderaan een notitie

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet tekst onderaan een bestaande notitie.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.notities` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `notitie.schrijven` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `notitie_aanvullen` (`urenmcp/mcp.mjs:1441-1444`), functie `notitieAanvullen` (`urenmcp/mcp.mjs:498-503`); roept `POST /api/notities/:id/aanvullen` aan (`urenmcp/mcp.mjs:501`, `notities.mjs:304`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De tekst is 1 tot 20.000 tekens (`urenmcp/mcp.mjs:1443`). De actie loopt door `schrijf` zonder `opdracht_id`; audit `mcp.notitie_aanvullen` (`urenmcp/mcp.mjs:501`). Er is geen tool om een notitie te wijzigen of weg te halen (`urenmcp/mcp.mjs:473`, `urenmcp/mcp.mjs:1427-1445`).
- **Gegevens:** schrijft `audit_event`; de aanvulling schrijft de route.
- **Toets:** `urenmcp/toets.mjs:702-703`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieAanvullen` | `urenmcp/mcp.mjs:498` |
