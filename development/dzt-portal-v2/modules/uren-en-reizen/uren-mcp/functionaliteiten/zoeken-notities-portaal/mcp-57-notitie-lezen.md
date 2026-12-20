# MCP-57 notitie_lezen: één notitie helemaal

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest één notitie met tekst, project, klant, open vragen en todo's.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.notities` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `notitie.schrijven` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `notitie_lezen` (`urenmcp/mcp.mjs:1432-1435`), functie `notitieLezen` (`urenmcp/mcp.mjs:483-490`); roept `GET /api/notities/:id` aan (`urenmcp/mcp.mjs:486`, `notities.mjs:107`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Van de vragen komen vraag en antwoord mee; van de todo's titel, deadline en stand (`urenmcp/mcp.mjs:489`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:701-704`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieLezen` | `urenmcp/mcp.mjs:483` |
