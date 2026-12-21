# MCP-28 po_maken: een inkooporder op een inkooptaak

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt een inkooporder aan een leverancier op een inkooptaak van een project. Leverancier, artikelen en aantallen komen uit de taak.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`). Niet de rol stagiair (`urenmcp/mcp.mjs:892`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `po_maken` (`urenmcp/mcp.mjs:1216-1225`), functie `poMaken` (`urenmcp/mcp.mjs:890-902`); roept `GET /api/inkoopordertaak/:id` en `POST /api/inkoopordertaak/:id` aan (`urenmcp/mcp.mjs:894`, `urenmcp/mcp.mjs:899`, `inkooporder/inkooporder.mjs:137`, `inkooporder/inkooporder.mjs:147`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De taak wordt gevonden als projecttaak op id of sleutel (`urenmcp/mcp.mjs:893`). De regels uit de taak moeten er zijn en elk een heel aantal hebben, anders 400 met de verwijzing naar de knop in het portaal (`urenmcp/mcp.mjs:897`). Standaard taal `nl`; `leverancier` uit de aanroep gaat voor die uit de taak (`urenmcp/mcp.mjs:895-896`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.po_maken` met het id van de taak (`urenmcp/mcp.mjs:898`). Het antwoord geeft het nummer, de Drive-link en het adres van de PDF op de host van het portaal, die hard in de code staat (`urenmcp/mcp.mjs:85`, `urenmcp/mcp.mjs:900`).
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de inkooporder schrijft de route.
- **Toets:** alleen de naam in de lijst van `tools/list` (`urenmcp/toets.mjs:193`); geen aanroep gevonden in `urenmcp/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`; de routes van `inkooporder/` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poMaken` | `urenmcp/mcp.mjs:890` |
| `PORTAAL_APP` | `urenmcp/mcp.mjs:85` |
