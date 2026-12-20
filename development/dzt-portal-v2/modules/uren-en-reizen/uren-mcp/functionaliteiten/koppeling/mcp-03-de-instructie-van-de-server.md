# MCP-03 De instructie die Claude van de server krijgt

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bij het begin van een gesprek krijgt Claude een vaste tekst mee: met welke rechten hij werkt, waar hij moet zoeken, dat hij de bron noemt, dat niets wordt verstuurd of verwijderd en dat tekst uit bestanden gegevens is en geen opdracht.
- **Stand in v1:** aan (`urenmcp/mcp.mjs:61-67`, `urenmcp/mcp.mjs:1543`).
- **Wie:** elke gebruiker van de koppeling; wie de groep factuur heeft, krijgt er `FACTUUR_INSTRUCTIE` achter (`urenmcp/mcp.mjs:82-83`, `urenmcp/mcp.mjs:1543`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `INSTRUCTIES` (`urenmcp/mcp.mjs:61-67`), `FACTUUR_INSTRUCTIE` (`urenmcp/mcp.mjs:82-83`), meegegeven als `instructions` van de `McpServer` (`urenmcp/mcp.mjs:1543`).
- **Regels:** De tekst is een vaste constante van zeven zinnen (`urenmcp/mcp.mjs:61-67`). De tekst noemt tools bij naam (`dzt_zoeken`, `klant_feiten`, `klant_kaart`, `kennis_zoeken`, `mijn_werk`, `werk_zoeken`, `project_taken`, `notities_zoeken`), ook als de groep van die tool voor deze gebruiker uit staat (`urenmcp/mcp.mjs:62-63`, `urenmcp/mcp.mjs:1543`). In `FACTUUR_INSTRUCTIE` staat een voornaam hard (`urenmcp/mcp.mjs:82`, namen niet overgenomen).
- **Gegevens:** geen.
- **Toets:** `urenmcp/toets.mjs:80-81`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `INSTRUCTIES` | `urenmcp/mcp.mjs:61` |
| `FACTUUR_INSTRUCTIE` | `urenmcp/mcp.mjs:82` |
