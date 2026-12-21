# MCP-12 uur_wijzigen: een uur wijzigen dat via Claude is gezet

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude wijzigt één uur van de collega, maar alleen een uur dat eerder via Claude is geschreven. Weghalen bestaat niet in de koppeling.
- **Stand in v1:** achter de flag `uren.mcp` (beginwaarde `false`, `migraties/1111-uren-mcp.sql:8-9`). De tool staat altijd in `tools/list` (`urenmcp/mcp.mjs:1544`) en weigert bij de aanroep als de flag uit staat (`urenmcp/mcp.mjs:124`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met het recht `uur.eigen` (`urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:123`). Altijd het eigen account: een ander `gebruiker_id` wordt geweigerd (`urenmcp/mcp.mjs:133`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `uur_wijzigen` (`urenmcp/mcp.mjs:1087-1091`), functie `wijzigen` (`urenmcp/mcp.mjs:396-417`); roept `PUT /api/uren/:id` aan (`urenmcp/mcp.mjs:413`).
- **Regels:** De tool keurt eerst (`keur`, `urenmcp/mcp.mjs:121-125`): het account zit in de kring, het heeft `uur.eigen` en `uren.mcp` staat aan. `row_version` is verplicht (`urenmcp/mcp.mjs:399`). Het uur moet van de gebruiker zijn en `bron = 'claude'` hebben, anders 404; de rij wordt vastgezet met `FOR UPDATE` (`vanClaude`, `urenmcp/mcp.mjs:163-168`). Wat niet is meegegeven, blijft zoals het was (`urenmcp/mcp.mjs:403-404`). Daarna geldt `keurRegel`, waarbij het uur zelf niet meetelt in het dagtotaal (`urenmcp/mcp.mjs:405`, `urenmcp/mcp.mjs:159-161`). Hangt er een reis of rit aan het uur (het is een reisuur, er hangt een reisuur aan of er is een rit met `agenda_id` gelijk aan `uur:<id>`), dan mogen dag, project en taak niet veranderen: 409. Duur en omschrijving mogen wel (`urenmcp/mcp.mjs:408-411`). Blijven project en taak gelijk, dan gaat de bestaande `kwalificatie` mee naar de route (`urenmcp/mcp.mjs:412-413`). Audit `urenmcp.gewijzigd` (`urenmcp/mcp.mjs:414`). Er is geen tool om een uur weg te halen (`urenmcp/mcp.mjs:1068-1101`); het commentaar noemt dat een besluit van 17 november 2026 (`urenmcp/mcp.mjs:11`).
- **Gegevens:** leest `uur`, `rit`, `project`, `klant`, `audit_event`; schrijft `audit_event`. De wijziging zelf schrijft de route.
- **Toets:** `urenmcp/toets.mjs:116-127` (blok "wijzigen en weghalen"), `urenmcp/toets.mjs:164` (een uur met een reis).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wijzigen` | `urenmcp/mcp.mjs:396` |
| `vanClaude` | `urenmcp/mcp.mjs:163` |
| `keurRegel` | `urenmcp/mcp.mjs:151` |
