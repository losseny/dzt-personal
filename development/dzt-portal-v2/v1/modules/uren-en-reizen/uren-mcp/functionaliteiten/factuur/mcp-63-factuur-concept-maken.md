# MCP-63 factuur_concept_maken: een factuurconcept met vrije regels

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet voor de eigenaar een factuurconcept in het portaal met vrije regels. Het blijft een concept zonder nummer.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.factuur` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1505-mcp-factuur.sql:5-6`). De stand in productie is `[onbekend]`.
- **Wie:** alleen de eigenaar: niet het agent-account, met `cc.eigenaar` en met het e-mailadres dat hard in de code staat (`isEigenaar`, `urenmcp/mcp.mjs:80-81`, `urenmcp/mcp.mjs:78`; adres niet overgenomen).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `factuur_concept_maken` (`urenmcp/mcp.mjs:1464-1470`), functie `factuurConceptMaken` (`urenmcp/mcp.mjs:612-638`); roept `POST /api/facturen` aan (`urenmcp/mcp.mjs:629`, `facturen.mjs:327`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). 1 tot 30 regels (`urenmcp/mcp.mjs:614`, `urenmcp/mcp.mjs:1469`). Een bedrag is tekst in hele centen, ook negatief (`urenmcp/mcp.mjs:1463`). De klant wordt gezocht met `klantVan` (`urenmcp/mcp.mjs:616`). Een `project_id` moet bestaan en bij die klant horen, anders 400 (`urenmcp/mcp.mjs:617-621`). De aanroep geeft altijd `uur_ids: []` mee en elke regel krijgt `bron: 'vrij'` (`urenmcp/mcp.mjs:623-624`). Hooguit `FACTUUR_PER_DAG = 10` per dag, geteld op de actie `mcp.factuur_concept`; daarboven 429 (`urenmcp/mcp.mjs:84`, `urenmcp/mcp.mjs:626-628`). Na het maken leest de functie het concept terug met drie waarschuwingen: een dubbel concept, een invulveld in de tekst en een ander btw-tarief dan eerder (`urenmcp/mcp.mjs:630-634`, met `DUBBEL_CONCEPT`, `INVULVELD` en `BTW_TWIJFEL` uit `facturen.mjs`). De actie loopt door `schrijf` met optioneel `opdracht_id`; audit `mcp.factuur_concept` (`urenmcp/mcp.mjs:625`). In de tekst `verder` staat een voornaam hard (`urenmcp/mcp.mjs:636`, namen niet overgenomen).
- **Gegevens:** leest `project`, `factuur`, `factuur_regel`, `klant`, `audit_event`; schrijft `audit_event` en `command_receipt`; het concept schrijft de route.
- **Toets:** `urenmcp/toets.mjs:728-752`.
- **Zekerheid:** `[gecontroleerd]` voor de tool; `facturen.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `factuurConceptMaken` | `urenmcp/mcp.mjs:612` |
| `FACTUUR_PER_DAG` | `urenmcp/mcp.mjs:84` |
| `isEigenaar` | `urenmcp/mcp.mjs:81` |
