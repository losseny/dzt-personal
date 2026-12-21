# MCP-46 offerte_producten: de productdatabase voor offertes

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de producten die in een offerte kunnen, met code, naam, fabrikant en prijzen.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.offerte` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `offerte.schrijven` en `product.lezen` (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1345`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `offerte_producten` (`urenmcp/mcp.mjs:1346-1350`), functie `offerteProducten` (`urenmcp/mcp.mjs:973-980`); roept `GET /api/producten` aan (`urenmcp/mcp.mjs:976`, `producten.mjs:273`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Alleen actieve producten; `zoek` kijkt in code, naam en fabrikant; hooguit 100 terug (`urenmcp/mcp.mjs:976`). `inkoop_cent` en `bron` komen alleen mee als de route ze geeft; het commentaar zegt dat de route ze voor ieder ander dan de eigenaar weglaat (`urenmcp/mcp.mjs:977-979`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:425`, `urenmcp/toets.mjs:459`, `urenmcp/toets.mjs:472`.
- **Zekerheid:** `[gecontroleerd]`; `producten.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerteProducten` | `urenmcp/mcp.mjs:973` |
