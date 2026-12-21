# MCP-54 klant_aanmaken: een nieuwe klant

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude maakt een nieuwe klant aan met een adres en eventueel een eerste contactpersoon. Lijkt de naam op een bestaande klant, dan weigert de server.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.klanten` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` en `beheer.stamdata` (`urenmcp/mcp.mjs:450`, `urenmcp/mcp.mjs:1412`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `klant_aanmaken` (`urenmcp/mcp.mjs:1412-1418`), functie `klantAanmaken` (`urenmcp/mcp.mjs:448-463`), `lijktOpKlant` (`urenmcp/mcp.mjs:104-113`); roept `POST /api/klanten` aan (`urenmcp/mcp.mjs:459`, `server.mjs:831`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Zonder `beheer.stamdata`: 403 (`urenmcp/mcp.mjs:450`). Hooguit 10 per persoon per dag, geteld in `audit_event` op de actie `mcp.klant_aanmaken`; daarboven 429 (`urenmcp/mcp.mjs:453-455`). De naam wordt vergeleken met alle klanten, ook die uit staan. Hij lijkt als de kern gelijk is zonder spaties, als alle woorden van de kortste in de langste zitten of als bij evenveel woorden precies één woord van minstens vijf letters één letter scheelt (`urenmcp/mcp.mjs:104-113`, `urenmcp/mcp.mjs:456`). De kern van een naam: kleine letters, zonder accenten en leestekens en zonder een vaste lijst rechtsvormen en lidwoorden (`urenmcp/mcp.mjs:93-94`). Bij een gelijkenis: 409 met hooguit vijf namen (`urenmcp/mcp.mjs:457-458`). In die tekst en in `let_op` staat een voornaam hard (`urenmcp/mcp.mjs:458`, `urenmcp/mcp.mjs:462`, namen niet overgenomen). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.klant_aanmaken` met het id van het contact (`urenmcp/mcp.mjs:452`). In het commentaar bij `lijktOpKlant` staan voorbeeldnamen (`urenmcp/mcp.mjs:101-102`, namen niet overgenomen).
- **Gegevens:** leest `klant` (`urenmcp/mcp.mjs:456`) en `audit_event`; schrijft `audit_event` en `command_receipt`; de klant schrijft de route.
- **Toets:** `urenmcp/toets.mjs:643-665`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantAanmaken` | `urenmcp/mcp.mjs:448` |
| `lijktOpKlant`, `naamKern`, `eenVerschil`, `RECHTSVORM` | `urenmcp/mcp.mjs:104`, `urenmcp/mcp.mjs:94`, `urenmcp/mcp.mjs:95`, `urenmcp/mcp.mjs:93` |
