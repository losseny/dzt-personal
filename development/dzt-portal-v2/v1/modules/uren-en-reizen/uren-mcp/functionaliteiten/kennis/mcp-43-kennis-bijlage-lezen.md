# MCP-43 kennis_bijlage_lezen: de tekst van één bijlage

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de tekst van één script of tekstbestand uit de kennisbank.
- **Stand in v1:** achter de flags `uren.mcp`, `mcp.kennis` en `learning.kennis.bijlagen` (alle drie beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`, `migraties/1415-kennis-bijlagen.sql:21-22`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_bijlage_lezen` (`urenmcp/mcp.mjs:1331-1335`), functie `kennisBijlageLezen` (`urenmcp/mcp.mjs:956-962`); roept `GET /api/learningkennisbijlage` aan (`urenmcp/mcp.mjs:958`, `learning/kennis.mjs:464`).
- **Regels:** De tool keurt de groep kennis en daarna de groep bijlagen (`urenmcp/mcp.mjs:957`); elk met het account, `uren.mcp`, het recht en de eigen vlag (`urenmcp/mcp.mjs:127-132`). Een PDF wordt geweigerd: 400 (`urenmcp/mcp.mjs:959`). De tekst wordt als UTF-8 gelezen en afgekapt op 200.000 tekens, met `afgekapt` erbij (`urenmcp/mcp.mjs:960-961`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:403`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisBijlageLezen` | `urenmcp/mcp.mjs:956` |
