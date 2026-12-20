# MCP-47 offerte_opstellen: een conceptofferte opstellen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude stelt een conceptofferte op voor een klant en laat de server de PDF met controle maken. De offerte blijft een concept. Een eigen concept kan opnieuw worden opgesteld.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.offerte` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:7`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `offerte.schrijven` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude. Het antwoord geeft een link naar het concept in Command (`urenmcp/mcp.mjs:75`, `urenmcp/mcp.mjs:993`).
- **Routes, functie of taak:** tool `offerte_opstellen` (`urenmcp/mcp.mjs:1353-1376`), functie `offerteOpstellen` (`urenmcp/mcp.mjs:981-996`); roept `POST /api/offerteconcept` en `POST /api/offertes/:id/pdf` aan (`urenmcp/mcp.mjs:988`, `urenmcp/mcp.mjs:991`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De klant wordt gezocht met `klantVan` (`urenmcp/mcp.mjs:983`). `vervangt` moet een eigen concept zijn dat via Claude is opgesteld en nog concept is; anders 404 (`eigenConcept`, `urenmcp/mcp.mjs:250-256`, `urenmcp/mcp.mjs:985`). De actie loopt door `schrijf` met optioneel `opdracht_id`; de daglimiet `offerte_opstellen` geldt (standaard 20, `urenmcp/limieten.mjs:8`). Audit `mcp.offerte_opstellen` met het nummer (`urenmcp/mcp.mjs:987`). De PDF wordt in een tweede, eigen transactie gemaakt. Mislukt dat, dan blijft het concept staan en staat de fout in `controle` (`urenmcp/mcp.mjs:989-992`). Het antwoord geeft de bedragen, de waarschuwingen, de calculatie en twee adressen met hosts die hard in de code staan (`urenmcp/mcp.mjs:75`, `urenmcp/mcp.mjs:85`, `urenmcp/mcp.mjs:993-995`). Grenzen in het schema: 1 tot 6 onderdelen, titel 3 tot 300 tekens, scope 10 tot 10.000 tekens, bedragen als tekst in hele centen (`urenmcp/mcp.mjs:1110`, `urenmcp/mcp.mjs:1360-1374`).
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de offerte schrijft de route.
- **Toets:** `urenmcp/toets.mjs:426-431`, `urenmcp/toets.mjs:452-489`, `urenmcp/toets.mjs:507-516` (vervangt).
- **Zekerheid:** `[gecontroleerd]` voor de tool; de prijsregels staan in de route en zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerteOpstellen` | `urenmcp/mcp.mjs:981` |
| `eigenConcept` | `urenmcp/mcp.mjs:250` |
| `klantVan` | `urenmcp/mcp.mjs:243` |
| het schema | `urenmcp/mcp.mjs:1360-1375` |
