# MCP-27 ticket_naar_sales: een ticket omzetten naar een kans

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een ticket dat geen support is maar sales, krijgt een kans in Sales of wijst naar een bestaande kans. Het ticket gaat daarna op geannuleerd met een interne opmerking.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** alleen wie `team` heeft en het recht `cc.eigenaar` (`urenmcp/mcp.mjs:1210`). De kansroute keurt daarnaast zelf (`urenmcp/mcp.mjs:586`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `ticket_naar_sales` (`urenmcp/mcp.mjs:1210-1215`), functie `ticketNaarSales` (`urenmcp/mcp.mjs:589-610`); roept `GET /api/kansen/:id` of `POST /api/kansen`, `POST /api/werk/:id/opmerking` en `PUT /api/werk/:id` aan (`urenmcp/mcp.mjs:598`, `urenmcp/mcp.mjs:601`, `urenmcp/mcp.mjs:605`, `urenmcp/mcp.mjs:607`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Alleen bij een ticket (`urenmcp/mcp.mjs:592`). Een ticket met status `geannuleerd` of `dubbel` geeft 409 (`urenmcp/mcp.mjs:596`). Zonder `kans_id` moet het ticket een klant hebben, anders 400 (`urenmcp/mcp.mjs:600`). De nieuwe kans krijgt de titel van het ticket of `naam`, tot 200 tekens, met de gebruiker als eigenaar (`urenmcp/mcp.mjs:601-602`). Alles gebeurt in één transactie van `schrijf`: kans, opmerking en status (`urenmcp/mcp.mjs:593-609`). Na de opmerking leest de functie de `row_version` opnieuw voordat hij de status zet (`urenmcp/mcp.mjs:606-607`). Audit `mcp.ticket_naar_sales` met het id van de kans (`urenmcp/mcp.mjs:593`). In de beschrijving van de tool staat een voornaam en een productnaam (`urenmcp/mcp.mjs:1211`, namen niet overgenomen).
- **Gegevens:** leest `werkitem`; schrijft `audit_event` en `command_receipt`; de rest via de routes.
- **Toets:** `urenmcp/toets.mjs:270-278`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketNaarSales` | `urenmcp/mcp.mjs:589` |
| `'POST /api/kansen'` | `salesdb/kansen.mjs:307` |
