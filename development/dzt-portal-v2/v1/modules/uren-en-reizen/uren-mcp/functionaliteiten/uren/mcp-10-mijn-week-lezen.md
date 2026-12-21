# MCP-10 mijn_week_lezen: je uren van één week

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de uren van de collega van één week per regel en ziet of de week nog open is.
- **Stand in v1:** achter de flag `uren.mcp` (beginwaarde `false`, `migraties/1111-uren-mcp.sql:8-9`). De tool staat altijd in `tools/list` (`urenmcp/mcp.mjs:1544`) en weigert bij de aanroep als de flag uit staat (`urenmcp/mcp.mjs:124`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met het recht `uur.eigen` (`urenmcp/mcp.mjs:120`, `urenmcp/mcp.mjs:123`). Altijd het eigen account: een ander `gebruiker_id` wordt geweigerd (`urenmcp/mcp.mjs:133`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `mijn_week_lezen` (`urenmcp/mcp.mjs:1072-1075`), functie `week` (`urenmcp/mcp.mjs:322-333`); roept `GET /api/uren` en `GET /api/weken` aan (`urenmcp/mcp.mjs:327`).
- **Regels:** De tool keurt eerst (`keur`, `urenmcp/mcp.mjs:121-125`): het account zit in de kring, het heeft `uur.eigen` en `uren.mcp` staat aan. Zonder `week` geldt de maandag van vandaag in Amsterdam (`urenmcp/mcp.mjs:324`). `week` moet een geldige datum en een maandag zijn, anders 400 (`urenmcp/mcp.mjs:325`). De periode is de maandag tot en met zes dagen later (`urenmcp/mcp.mjs:326`). Zonder weekstatus geldt `concept`; `open` is waar als de status niet `ingediend` of `goedgekeurd` is (`urenmcp/mcp.mjs:86`, `urenmcp/mcp.mjs:328-329`). Per regel: id, `row_version`, datum, klant, project, taak, duur in minuten, notitie, `via_claude` (bron is `claude`), `vast` (vergrendeld), `reis_bij` (het klantuur van een reisuur) en `bij` (de projecttaak of het ticket) (`urenmcp/mcp.mjs:330-332`).
- **Gegevens:** geen eigen SQL; via de routes `GET /api/uren` (`server.mjs:698`) en `GET /api/weken` (`uren.mjs:789`) van de module Uren.
- **Toets:** `urenmcp/toets.mjs:111`, `urenmcp/toets.mjs:114` (blok "lezen"); `urenmcp/toets.mjs:253` (het veld `bij`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `week` | `urenmcp/mcp.mjs:322` |
| `VAST` | `urenmcp/mcp.mjs:86` |
| `maandagVan`, `amsterdamDatum` | `uren.mjs` (import in `urenmcp/mcp.mjs:47`) |
