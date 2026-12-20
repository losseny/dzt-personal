# MCP-68 mail_opmaken: een mail in de huisstijl opmaken

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude laat een mail opmaken in de huisstijl en krijgt HTML en platte tekst terug. Er wordt niets verstuurd en geen concept gemaakt.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.stijl` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1340-mcp-stijl.sql:36-37`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `mail_opmaken` (`urenmcp/mcp.mjs:1512-1521`), functie `mailOpmaken` (`urenmcp/mcp.mjs:1046-1050`); roept `POST /api/stijlmail` aan (`urenmcp/mcp.mjs:1049`, `huisstijl/routes.mjs:154`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De klant is optioneel en wordt gezocht met `klantVan` (`urenmcp/mcp.mjs:1048`). De aanroep gaat via `lees`, dus met de gewone databaseverbinding en buiten `schrijf`: geen plafond en geen audit in deze laag (`urenmcp/mcp.mjs:1049`, `urenmcp/mcp.mjs:176`). Grenzen in het schema: 1 tot 40 blokken, onderwerp tot 150 tekens (`urenmcp/mcp.mjs:1517-1518`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `huisstijl/toets.mjs:246-249`.
- **Zekerheid:** `[gecontroleerd]` voor de tool.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mailOpmaken` | `urenmcp/mcp.mjs:1046` |
