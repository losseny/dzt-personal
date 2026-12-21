# MCP-25 taak_aanmaken: één of meer projecttaken maken

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet één taak of een hele lijst taken in een project. Per taak komt terug of het lukte. Met een bron en een extern id werkt een tweede import de bestaande taak bij.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`.
- **Wie:** de kring met `werk.gebruiken`: de tool staat alleen in de lijst als `team` waar is (`urenmcp/mcp.mjs:426`, `urenmcp/mcp.mjs:1167`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `taak_aanmaken` (`urenmcp/mcp.mjs:1186-1198`), functie `taakAanmaken` (`urenmcp/mcp.mjs:835-868`); roept `POST /api/werkprojecten/:id/stappen` en `PUT /api/projectstappen/:id` aan (`urenmcp/mcp.mjs:854`, `urenmcp/mcp.mjs:858`, `urenmcp/mcp.mjs:861`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Daarna eist de functie zelf nog `werk.gebruiken` (403). (`urenmcp/mcp.mjs:837`) Per aanroep 1 tot `per_aanroep` taken van de persoon (standaard 200); het schema laat tot de harde grens van 400 toe (`urenmcp/mcp.mjs:838-839`, `urenmcp/mcp.mjs:1197`, `urenmcp/limieten.mjs:8-9`). Elke taak heeft een eigen `schrijf` en dus een eigen transactie en uitslag (`urenmcp/mcp.mjs:842-865`). `bron` en `extern_id` horen bij elkaar (`urenmcp/mcp.mjs:846`). Bestaat er al een `projectstap` met die combinatie, dan wordt die bijgewerkt met zijn huidige `row_version` (`urenmcp/mcp.mjs:847`, `urenmcp/mcp.mjs:852-855`). De eigenaar is een id of een naam uit het team; een onbekende naam blijft als `eigenaar_naam` staan (`wieVan`, `urenmcp/mcp.mjs:282-292`). De teamlijst komt uit de query `TEAM` van `werk/routes.mjs` (`urenmcp/mcp.mjs:840`). Status `open` wordt `todo`; prioriteit is een woord of 1 tot 4; `labels` worden `tags` (`taakVelden`, `urenmcp/mcp.mjs:294-305`). Een nieuwe taak zonder titel: 400 (`urenmcp/mcp.mjs:857`). Na het aanmaken volgt zo nodig een tweede aanroep voor de overige velden (`urenmcp/mcp.mjs:860-861`). De daglimiet `taak_aanmaken` geldt (standaard 1000, `urenmcp/limieten.mjs:8`). Audit `mcp.taak_aanmaken` per taak (`urenmcp/mcp.mjs:851`). De lijsten worden per aanroep één keer opgehaald (`urenmcp/mcp.mjs:841`, `urenmcp/mcp.mjs:848`).
- **Gegevens:** leest `projectstap` en `gebruiker` (via `TEAM`); schrijft `audit_event`.
- **Toets:** `urenmcp/toets.mjs:293`, `urenmcp/toets.mjs:307-327`, `urenmcp/toets.mjs:354-356` (stagiair), `urenmcp/toets.mjs:596` (per aanroep).
- **Zekerheid:** `[gecontroleerd]`; de query `TEAM` in `werk/routes.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `taakAanmaken` | `urenmcp/mcp.mjs:835` |
| `wieVan` | `urenmcp/mcp.mjs:282` |
| `taakVelden` | `urenmcp/mcp.mjs:294` |
| `projectVan` | `urenmcp/mcp.mjs:265` |
