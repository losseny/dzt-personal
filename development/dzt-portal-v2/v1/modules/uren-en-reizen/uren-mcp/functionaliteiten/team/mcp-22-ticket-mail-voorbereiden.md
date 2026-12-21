# MCP-22 ticket_mail_voorbereiden: alles voor een mail aan de klant over een ticket

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude haalt op wat nodig is om een mail aan de klant over één ticket te schrijven: het ticket, de berichten, de contactpersonen van de klant als enige toegestane ontvangers, het onderwerp en een werkwijze. Het concept maakt de collega met zijn eigen Gmail-koppeling; het portaal schrijft of verstuurt niets.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`). Niet de rollen stagiair en partner (`urenmcp/mcp.mjs:674`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `ticket_mail_voorbereiden` (`urenmcp/mcp.mjs:1168-1172`), functie `ticketMail` (`urenmcp/mcp.mjs:672-691`); roept `GET /api/werk/:id` aan (`urenmcp/mcp.mjs:677`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Alleen bij een ticket, niet bij een projecttaak (`urenmcp/mcp.mjs:676`). De ontvangers komen uit `klant_contact` van de klant van het ticket: niet weggehaald en met een e-mailadres dat aan een vast patroon voldoet; de primaire contactpersoon eerst (`urenmcp/mcp.mjs:679-681`). De omschrijving tot 20.000 tekens; de laatste 20 berichten met tekst, elk tot 4000 tekens (`urenmcp/mcp.mjs:683-684`). Het onderwerp is `[<sleutel>] <titel>`, afgekapt op 200 tekens (`urenmcp/mcp.mjs:685`). Het Cc-adres staat hard in de code (`urenmcp/mcp.mjs:685`, adres niet overgenomen). Het veld `werkwijze` is een vaste tekst met aanwijzingen voor Claude (`urenmcp/mcp.mjs:686-689`). De tool schrijft niets en heeft geen audit (`urenmcp/mcp.mjs:672-691`).
- **Gegevens:** leest `werkitem`, `klant`, `klant_contact` (`urenmcp/mcp.mjs:678-681`).
- **Toets:** `urenmcp/toets.mjs:280-287` (blok "Mail met mijn Claude").
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketMail` | `urenmcp/mcp.mjs:672` |
| de query op `klant_contact` | `urenmcp/mcp.mjs:679-681` |
