# MCP-64 factuur_proforma: de link naar de pro forma

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude geeft de link naar de pro forma van een factuurconcept in het portaal.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.factuur` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1505-mcp-factuur.sql:5-6`). De stand in productie is `[onbekend]`.
- **Wie:** alleen de eigenaar: niet het agent-account, met `cc.eigenaar` en met het e-mailadres dat hard in de code staat (`isEigenaar`, `urenmcp/mcp.mjs:80-81`, `urenmcp/mcp.mjs:78`; adres niet overgenomen).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `factuur_proforma` (`urenmcp/mcp.mjs:1471-1474`), functie `factuurProforma` (`urenmcp/mcp.mjs:639-646`); roept `GET /api/facturen/:id` aan (`urenmcp/mcp.mjs:642`, `facturen.mjs:302`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Alleen bij de status `concept`, anders 409 (`urenmcp/mcp.mjs:643`). Het antwoord geeft `PF-<id>`, het totaal in centen en een link op de host van het portaal (`urenmcp/mcp.mjs:644`); de tool maakt zelf geen PDF.
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:753`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `factuurProforma` | `urenmcp/mcp.mjs:639` |
