# MCP-42 kennis_bijlagen: de scripts en bestanden bij een artikel

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest welke scripts en bestanden bij een artikel horen.
- **Stand in v1:** achter de flags `uren.mcp`, `mcp.kennis` en `learning.kennis.bijlagen` (alle drie beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`, `migraties/1415-kennis-bijlagen.sql:21-22`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_bijlagen` (`urenmcp/mcp.mjs:1327-1330`), functie `kennisBijlagen` (`urenmcp/mcp.mjs:951-955`); roept `GET /api/learningkennisbijlagen` aan (`urenmcp/mcp.mjs:953`, `learning/kennis.mjs:457`).
- **Regels:** De tool keurt de groep kennis en daarna de groep bijlagen (`urenmcp/mcp.mjs:952`); elk met het account, `uren.mcp`, het recht en de eigen vlag (`urenmcp/mcp.mjs:127-132`). De grootte komt terug in kB, afgerond en minstens 1 (`urenmcp/mcp.mjs:954`). `mag_toevoegen` komt van de route (`urenmcp/mcp.mjs:954`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:393-394`, `urenmcp/toets.mjs:402`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisBijlagen` | `urenmcp/mcp.mjs:951` |
| `BIJLAGE_VLAG` | `learning/kennis.mjs:245` |
