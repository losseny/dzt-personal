# MCP-09 mijn_projecten: de projecten en taken waarop je uren schrijft

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest op welke projecten en taken de collega uren mag schrijven, met de id's die `uren_schrijven` nodig heeft.
- **Stand in v1:** achter de flag `uren.mcp` (beginwaarde `false`, `migraties/1111-uren-mcp.sql:8-9`). De tool staat altijd in `tools/list` (`urenmcp/mcp.mjs:1544`) en weigert bij de aanroep als de flag uit staat (`urenmcp/mcp.mjs:124`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met het recht `uur.eigen` (`urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:123`). Altijd het eigen account: een ander `gebruiker_id` wordt geweigerd (`urenmcp/mcp.mjs:133`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `mijn_projecten` (`urenmcp/mcp.mjs:1069-1071`), functie `projecten` (`urenmcp/mcp.mjs:312-321`); roept `GET /api/lijsten` aan (`urenmcp/mcp.mjs:314`).
- **Regels:** De tool keurt eerst (`keur`, `urenmcp/mcp.mjs:121-125`): het account zit in de kring, het heeft `uur.eigen` en `uren.mcp` staat aan. Alleen actieve projecten (`urenmcp/mcp.mjs:317`). Een project valt weg als de naam van het project of van de klant door `PRIVE` uit `uren.mjs` wordt herkend (`urenmcp/mcp.mjs:116`, `urenmcp/mcp.mjs:317`). Per project alleen de actieve taken die aan dat project hangen; een project zonder zulke taken valt weg (`urenmcp/mcp.mjs:316`, `urenmcp/mcp.mjs:319-320`).
- **Gegevens:** geen eigen SQL; de gegevens komen uit de route `GET /api/lijsten` (`server.mjs:697`).
- **Toets:** `urenmcp/toets.mjs:85`, `urenmcp/toets.mjs:90` (blok "projecten en schrijven").
- **Zekerheid:** `[gecontroleerd]`; de route `GET /api/lijsten` zelf is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projecten` | `urenmcp/mcp.mjs:312` |
| `keur` | `urenmcp/mcp.mjs:121` |
| `privé` | `urenmcp/mcp.mjs:116` |
| de registratie | `urenmcp/mcp.mjs:1069` |
