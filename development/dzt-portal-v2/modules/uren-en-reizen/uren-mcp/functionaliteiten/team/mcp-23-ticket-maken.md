# MCP-23 ticket_maken: een nieuw ticket in Service

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt een nieuw ticket, met een titel en optioneel een omschrijving, klant, prioriteit en eigenaar.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `ticket_maken` (`urenmcp/mcp.mjs:1173-1178`), functie `ticketMaken` (`urenmcp/mcp.mjs:692-700`); roept `POST /api/werk` aan (`urenmcp/mcp.mjs:698`, `werk/routes.mjs:623`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:694`) De klant wordt gezocht met `klantVan`: een naam moet op precies één actieve klant passen (`urenmcp/mcp.mjs:695`, `urenmcp/mcp.mjs:243-249`). Alleen `titel`, `omschrijving`, `prioriteit`, `toegewezen_aan` en `klant_id` gaan naar de route (`urenmcp/mcp.mjs:696`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.ticket_maken` met het id van de klant (`urenmcp/mcp.mjs:697`). De daglimiet `ticket_maken` van de persoon geldt (standaard 200, `urenmcp/limieten.mjs:8`, `urenmcp/mcp.mjs:221`). Titel 1 tot 500 tekens, omschrijving tot 20.000 (`urenmcp/mcp.mjs:1175`).
- **Gegevens:** schrijft `audit_event` en `command_receipt`; het ticket schrijft de route.
- **Toets:** `urenmcp/toets.mjs:262-267`, `urenmcp/toets.mjs:594-595` (de eigen limiet).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketMaken` | `urenmcp/mcp.mjs:692` |
| `klantVan` | `urenmcp/mcp.mjs:243` |
| `PER_DAG` | `urenmcp/mcp.mjs:74` |
