# MCP-13 reis_schrijven: de reis bij een klantuur

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet bij één klantuur van de collega de reis: heen en terug met de reistijd als eigen uur en de rit met kilometers, of "geen reis".
- **Stand in v1:** achter de flag `uren.mcp` (beginwaarde `false`, `migraties/1111-uren-mcp.sql:8-9`). De tool staat altijd in `tools/list` (`urenmcp/mcp.mjs:1544`) en weigert bij de aanroep als de flag uit staat (`urenmcp/mcp.mjs:124`). De stand in productie is `[onbekend]`. De aangeroepen route staat volgens het commentaar achter `uren.reisrij` (`urenmcp/mcp.mjs:374`); die vlag hoort bij de module Uren.
- **Wie:** de kring met het recht `uur.eigen` (`urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:123`). Altijd het eigen account: een ander `gebruiker_id` wordt geweigerd (`urenmcp/mcp.mjs:133`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `reis_schrijven` (`urenmcp/mcp.mjs:1092-1100`), functie `reis` (`urenmcp/mcp.mjs:377-395`); roept `POST /api/urenreis` aan (`urenmcp/mcp.mjs:387`, `urenapp/routes.mjs:371`).
- **Regels:** De tool keurt eerst (`keur`, `urenmcp/mcp.mjs:121-125`): het account zit in de kring, het heeft `uur.eigen` en `uren.mcp` staat aan. `km` is leeg of een getal van 0,1 tot 2000 (`urenmcp/mcp.mjs:380`, `urenmcp/mcp.mjs:1097`). `soort` is `retour` of `geen`; `vervoer` is één van zeven vaste waarden (`urenmcp/mcp.mjs:1096-1098`). Het plafond van 200 per dag geldt ook hier (`urenmcp/mcp.mjs:382`). Niet privé: de notitie, de projectnaam en de klantnaam van het uur en de bestemming gaan langs `PRIVE` (`urenmcp/mcp.mjs:384-386`). De kilometers gaan als hectometers naar de route (`Math.round(km * 10)`, `urenmcp/mcp.mjs:388`). Komt er een reisuur terug, dan krijgt dat `bron = 'claude'` (`urenmcp/mcp.mjs:389`). Audit `urenmcp.reis` met het id van de rit en van het reisuur (`urenmcp/mcp.mjs:390`). Het antwoord geeft de kilometers zoals ze op de rit staan, niet zoals ze zijn meegegeven (`urenmcp/mcp.mjs:391-393`).
- **Gegevens:** leest `uur`, `project`, `klant`, `rit`, `audit_event`; schrijft `uur.bron` en `audit_event`. De rit en het reisuur schrijft de route.
- **Toets:** `urenmcp/toets.mjs:139-173` (blok "reis_schrijven" en de review van 19 november 2026).
- **Zekerheid:** `[gecontroleerd]` voor `urenmcp/mcp.mjs`; `POST /api/urenreis` hoort bij de module Uren.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reis` | `urenmcp/mcp.mjs:377` |
| het schema | `urenmcp/mcp.mjs:1096-1099` |
| `'POST /api/urenreis'` | `urenapp/routes.mjs:371` |
