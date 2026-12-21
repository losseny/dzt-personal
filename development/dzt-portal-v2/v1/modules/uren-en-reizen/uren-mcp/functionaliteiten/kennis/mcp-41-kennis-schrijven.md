# MCP-41 kennis_schrijven: een artikel maken of bijwerken

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt een nieuw artikel in de kennisbank of werkt een bestaand artikel bij met de velden die hij meegeeft.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.kennis` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_schrijven` (`urenmcp/mcp.mjs:1314-1324`), functie `kennisSchrijven` (`urenmcp/mcp.mjs:941-948`); roept `POST /api/learningkennisschrijf` aan (`urenmcp/mcp.mjs:944`, `learning/kennis.mjs:379`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Zonder `id` is het een nieuw artikel (`urenmcp/mcp.mjs:943-944`). Grenzen in het schema: titel tot 300, symptoom en oplossing tot 4000, inhoud tot 60.000 tekens; `soort` is één van acht vaste waarden (`urenmcp/mcp.mjs:1320-1323`). De actie loopt door `schrijf` zonder `opdracht_id`; audit `mcp.kennis_schrijven` met `nieuw` en `getest` (`urenmcp/mcp.mjs:943`). Het antwoord geeft een link naar het artikel via `kennisLink` uit `learning/link.mjs` (`urenmcp/mcp.mjs:947`). De grens van 30 per dag, het weigeren van een klantnaam en het bewaren van de vorige versie staan in de beschrijving (`urenmcp/mcp.mjs:1317-1319`); ze horen bij de route.
- **Gegevens:** schrijft `audit_event`; het artikel schrijft de route.
- **Toets:** `urenmcp/toets.mjs:415-422`.
- **Zekerheid:** `[gecontroleerd]` voor de tool.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisSchrijven` | `urenmcp/mcp.mjs:941` |
| `kennisLink` | `learning/link.mjs` (niet gelezen) |
