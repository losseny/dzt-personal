# MCP-19 werk_lezen: één ticket of projecttaak lezen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest één ticket of één projecttaak met de stand, de omschrijving en de opmerkingen, plus de `row_version` die nodig is om het bij te werken.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`). Zonder `werk.gebruiken` komt een projecttaak uit Mijn werk, dus alleen het eigen werk (`urenmcp/mcp.mjs:562-564`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `werk_lezen` (`urenmcp/mcp.mjs:1141-1145`), functie `werkLezen` (`urenmcp/mcp.mjs:545-567`); roept `GET /api/werk/:id`, `GET /api/projectstappen/:id/opmerkingen`, `GET /api/werkprojecten/:id` of `GET /api/mijnwerk` aan (`urenmcp/mcp.mjs:549`, `urenmcp/mcp.mjs:555`, `urenmcp/mcp.mjs:559`, `urenmcp/mcp.mjs:563`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Het item wordt gevonden op id of op sleutel (`vind`, `urenmcp/mcp.mjs:229-241`). Een sleutel heeft twee tot vijf hoofdletters, een streepje en één tot zes cijfers (`urenmcp/mcp.mjs:232`). Bij een sleutel zoekt `vind` eerst een werkitem dat geen taak is; anders de projecttaak met die sleutel (`urenmcp/mcp.mjs:233-240`). Bij een ticket: de omschrijving tot 20.000 tekens, de laatste 50 berichten met elk hooguit 4000 tekens tekst (`urenmcp/mcp.mjs:550-552`). Bij een projecttaak leest de tool het project rechtstreeks uit `projectstap` (`urenmcp/mcp.mjs:556`) en zoekt hij de taak in de fases of in "zonder fase" (`urenmcp/mcp.mjs:559-561`). Niet gevonden: 404 (`urenmcp/mcp.mjs:565`). `kennis_suggesties` komt erbij als de groep kennis aan staat (zie MCP-45) (`urenmcp/mcp.mjs:553`, `urenmcp/mcp.mjs:566`). `let_op` staat bovenaan als de klant geen servicecontract heeft (`urenmcp/mcp.mjs:258`, `urenmcp/mcp.mjs:550`, `urenmcp/mcp.mjs:561`). Het antwoord gaat door `doeKort`: zonder lege velden (`urenmcp/mcp.mjs:1145`).
- **Gegevens:** leest `projectstap` (`urenmcp/mcp.mjs:556`); de rest via de routes.
- **Toets:** `urenmcp/toets.mjs:208-210`, `urenmcp/toets.mjs:381` (suggesties).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werkLezen` | `urenmcp/mcp.mjs:545` |
| `vind` | `urenmcp/mcp.mjs:229` |
| `kennisBij` | `urenmcp/mcp.mjs:192` |
| `REF` | `urenmcp/mcp.mjs:1104-1108` |
