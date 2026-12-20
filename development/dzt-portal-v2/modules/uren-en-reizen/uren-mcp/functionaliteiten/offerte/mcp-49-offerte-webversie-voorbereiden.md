# MCP-49 offerte_webversie_voorbereiden: stap 1 van de webofferte

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude vraagt een eenmalig adres aan om de zip van een webofferte naartoe te sturen. De zip is groter dan wat de koppeling per verzoek aanneemt.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.offerte` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `offerte.schrijven` (`urenmcp/mcp.mjs:76`). De eigenaar bij elke offerte; ieder ander alleen bij een eigen concept via Claude (`urenmcp/mcp.mjs:1009-1011`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `offerte_webversie_voorbereiden` (`urenmcp/mcp.mjs:1383-1388`), functie `offerteWebVoorbereiden` (`urenmcp/mcp.mjs:1007-1020`); roept `POST /api/offertes/:id/webupload` aan (`urenmcp/mcp.mjs:1014`, `webofferte/webofferte.mjs:258`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Voor de eigenaar zoekt de functie de offerte rechtstreeks in de tabel `offerte` op id of nummer; niet precies één: 404 (`urenmcp/mcp.mjs:1010-1012`). De actie loopt door `schrijf` zonder `opdracht_id`; audit `mcp.offerte_webversie_voorbereiden` met het id van de upload (`urenmcp/mcp.mjs:1013`). Het antwoord bevat twee kant-en-klare `curl`-opdrachten met het adres van de route erin (`urenmcp/mcp.mjs:1017-1018`). De grens van 25 MB en de geldigheid van 15 minuten staan in de beschrijving (`urenmcp/mcp.mjs:1384-1385`) en horen bij de route.
- **Gegevens:** leest `offerte` (`urenmcp/mcp.mjs:1010`); schrijft `audit_event`.
- **Toets:** `urenmcp/toets.mjs:433-441`, `urenmcp/toets.mjs:517-519`.
- **Zekerheid:** `[gecontroleerd]` voor de tool; `webofferte/webofferte.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerteWebVoorbereiden` | `urenmcp/mcp.mjs:1007` |
| `isEigenaar` | `urenmcp/mcp.mjs:81` |
