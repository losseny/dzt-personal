# MCP-14 mijn_werk: je open projecttaken en tickets

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest Mijn werk zoals het portaal het toont: de open projecttaken per project en de open tickets.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `mijn_werk` (`urenmcp/mcp.mjs:1117-1119`), functie `mijnWerk` (`urenmcp/mcp.mjs:530-535`); roept `GET /api/mijnwerk` aan (`urenmcp/mcp.mjs:532`, `werk/routes.mjs:311`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). In elk item wordt het veld `geen_contract` vervangen door `let_op` met de vaste tekst `GEEN_CONTRACT_TEKST` uit `werk/kern.mjs`; met een contract staat er niets (`urenmcp/mcp.mjs:258-259`, `urenmcp/mcp.mjs:532-534`).
- **Gegevens:** geen eigen SQL; via de route.
- **Toets:** `urenmcp/toets.mjs:212` (blok "werk").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mijnWerk` | `urenmcp/mcp.mjs:530` |
| `metContract`, `letOp` | `urenmcp/mcp.mjs:258-259` |
