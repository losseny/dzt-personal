# MCP-44 kennis_bijlage_toevoegen: een script of bestand bij een artikel zetten

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet een script of bestand bij een artikel in de kennisbank, als tekst of als base64. Een nieuwe versie verwijst naar de vorige.
- **Stand in v1:** achter de flags `uren.mcp`, `mcp.kennis` en `learning.kennis.bijlagen` (alle drie beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`, `migraties/1415-kennis-bijlagen.sql:21-22`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` en een rol buiten de lijst in `bijlageSchrijver` (`urenmcp/mcp.mjs:1336`, `learning/kennis.mjs:252`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_bijlage_toevoegen` (`urenmcp/mcp.mjs:1336-1343`), functie `kennisBijlageToevoegen` (`urenmcp/mcp.mjs:963-970`); roept `POST /api/learningkennisbijlage` aan (`urenmcp/mcp.mjs:968`, `learning/kennis.mjs:474`).
- **Regels:** De tool keurt de groep kennis en daarna de groep bijlagen (`urenmcp/mcp.mjs:964`); elk met het account, `uren.mcp`, het recht en de eigen vlag (`urenmcp/mcp.mjs:127-132`). Precies één van `tekst` en `base64` is gevuld, anders 400 (`urenmcp/mcp.mjs:965`). Tekst wordt naar base64 omgezet (`urenmcp/mcp.mjs:966`). Grenzen in het schema: tekst tot 2.000.000 tekens, base64 tot 2.700.000; de naam volgt een vast patroon (`urenmcp/mcp.mjs:1340-1342`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.kennis_bijlage_toevoegen` met het artikel en de SHA-256 (`urenmcp/mcp.mjs:967`). De keuring van de inhoud (klantnaam, geheim, IP-adres) staat in de beschrijving (`urenmcp/mcp.mjs:1338-1339`) en hoort bij de route.
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de bijlage schrijft de route.
- **Toets:** `urenmcp/toets.mjs:396-401`.
- **Zekerheid:** `[gecontroleerd]` voor de tool.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisBijlageToevoegen` | `urenmcp/mcp.mjs:963` |
| `bijlageSchrijver` | `learning/kennis.mjs:252` |
