# MCP-32 documentatie_lezen: de documentatie van een project in lagen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de documentatie van een project: per groep het aantal, de samenvatting, de plekken en de apparaten. Logins en wachtwoorden komen niet mee.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`. De plekken hangen volgens de tekst in het antwoord aan de schakelaar `projectdoc.punten` van een andere module (`urenmcp/mcp.mjs:761`).
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `documentatie_lezen` (`urenmcp/mcp.mjs:1255-1259`), functie `documentatieLezen` (`urenmcp/mcp.mjs:752-764`); roept `GET /api/projectdoc/:id` aan (`urenmcp/mcp.mjs:756`, `werk/projectdoc.mjs:235`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:754`) Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Van een rij met de soort `toegang` komen alleen id, soort en naam mee (`urenmcp/mcp.mjs:757`). Van elke andere rij een vaste veldenlijst; lege velden vallen weg (`urenmcp/mcp.mjs:757-759`). Met `soort` alleen de apparaten van die soort (`urenmcp/mcp.mjs:762`). Geeft de route geen plekken, dan is `plekken` leeg met een `let_op` over de schakelaar (`urenmcp/mcp.mjs:761`). Wat op het netwerk gevonden is, komt mee als `gevonden_op_netwerk` (`urenmcp/mcp.mjs:763`).
- **Gegevens:** geen eigen SQL; via de route.
- **Toets:** `urenmcp/toets.mjs:575` (blok "documentatie in lagen").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentatieLezen` | `urenmcp/mcp.mjs:752` |
