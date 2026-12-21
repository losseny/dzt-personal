# MCP-52 klant_feiten: de feiten van een klant als korte kaart

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de feiten van één klant als korte tekst, één regel per feit.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.klanten` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `klant_feiten` (`urenmcp/mcp.mjs:1400-1405`), functie `klantFeiten` (`urenmcp/mcp.mjs:437-440`); roept `GET /api/werkklant/:id/feiten` aan (`urenmcp/mcp.mjs:439`, `klanten/team.mjs:208`) en `feitenTekst` uit `klanten/feiten.mjs`.
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De klant wordt gevonden op id of op naam uit de eigen klantenlijst: eerst exact, anders op een deel; de zoekterm heeft minstens twee tekens en moet op precies één klant uitkomen (`klantId`, `urenmcp/mcp.mjs:178-190`). Het antwoord gaat door `doeKort` (`urenmcp/mcp.mjs:1405`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:666-682`.
- **Zekerheid:** `[gecontroleerd]`; `klanten/feiten.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantFeiten` | `urenmcp/mcp.mjs:437` |
| `klantId` | `urenmcp/mcp.mjs:178` |
