# MCP-33 documentatie_bijwerken: plekken en apparaten in één keer zetten

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude voegt plekken en apparaten van een project toe of wijzigt ze, in één aanroep. Dezelfde lijst nog eens sturen werkt bij en maakt niets dubbel.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `documentatie_bijwerken` (`urenmcp/mcp.mjs:1260-1265`), functie `documentatieBijwerken` (`urenmcp/mcp.mjs:765-792`); roept `PUT /api/projectdocpunt/:id`, `POST /api/projectdocpunt/:id`, `PUT /api/projectdocrij/:id` en `POST /api/projectdoc/:id` aan (`urenmcp/mcp.mjs:779-780`, `urenmcp/mcp.mjs:787-788`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:767`) Samen 1 tot 300 plekken en apparaten (`urenmcp/mcp.mjs:768`, `urenmcp/mcp.mjs:1264`). Het project wordt gevonden op `project_id`, op naam of code en/of op klant, uit de actieve projecten van `GET /api/lijsten`; het moet op precies één project uitkomen, anders komt de lijst van hooguit acht namen terug als fout (`projectVan`, `urenmcp/mcp.mjs:265-280`). Een plek wordt gevonden op id, anders op `nr` binnen het project; bestaat hij, dan wordt hij bijgewerkt met de `row_version` uit de database (`urenmcp/mcp.mjs:774-779`). Een id van een ander project: 400 (`urenmcp/mcp.mjs:778`). Een apparaat wordt gevonden op id, anders op soort en naam (`urenmcp/mcp.mjs:785`). Een nieuw apparaat heeft soort en naam nodig (`urenmcp/mcp.mjs:788`). `plek_nr` hangt een apparaat aan een plek; een onbekend nummer geeft 400; `null` maakt het los (`urenmcp/mcp.mjs:784`). Alles loopt in één transactie van `schrijf` met optioneel `opdracht_id`; audit `mcp.documentatie_bijwerken` met de telling van nieuw en gewijzigd (`urenmcp/mcp.mjs:770-772`, `urenmcp/mcp.mjs:790`).
- **Gegevens:** leest `projectdoc_punt` (`urenmcp/mcp.mjs:774`) en `projectdoc` (`urenmcp/mcp.mjs:782`); schrijft `audit_event` en `command_receipt`.
- **Toets:** `urenmcp/toets.mjs:567-574`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentatieBijwerken` | `urenmcp/mcp.mjs:765` |
| `PLEK`, `APPARAAT` | `urenmcp/mcp.mjs:1247-1254` |
