# MCP-60 feedback_geven: feedback op het portaal

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude geeft namens de collega feedback op het portaal door, zoals het formulier Feedback: wat er gebeurde, wat hij verwachtte en op welk scherm.
- **Stand in v1:** achter de flag `uren.mcp` alleen (beginwaarde `false`, `migraties/1111-uren-mcp.sql:8-9`); er is geen eigen vlag (`urenmcp/mcp.mjs:71`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `feedback_geven` (`urenmcp/mcp.mjs:1447-1452`), functie `feedbackGeven` (`urenmcp/mcp.mjs:514-521`); roept `POST /api/feedback` aan (`urenmcp/mcp.mjs:519`, `kantoor/feedback.mjs:194`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De vlag van de groep is hier dezelfde als de hoofdschakelaar. De soort is altijd `melding`; de `uuid` is de `opdracht_id` of een nieuwe UUID (`urenmcp/mcp.mjs:516`). De route wordt aangeroepen zonder de verbinding van de transactie van `schrijf`: het commentaar zegt dat de route in zijn eigen transactie schrijft (`urenmcp/mcp.mjs:517-519`). Audit `mcp.feedback_geven` (`urenmcp/mcp.mjs:518`). `gebeurd` 3 tot 2000 tekens, `verwacht` tot 2000, `scherm` tot 200 (`urenmcp/mcp.mjs:1451`). In het antwoord staat een voornaam hard (`urenmcp/mcp.mjs:520`, namen niet overgenomen).
- **Gegevens:** schrijft `audit_event` en `command_receipt`; de melding schrijft de route.
- **Toets:** `urenmcp/toets.mjs:188` (alleen aan `uren.mcp`), `urenmcp/toets.mjs:721`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `feedbackGeven` | `urenmcp/mcp.mjs:514` |
| `GROEP_VLAG.feedback` | `urenmcp/mcp.mjs:71` |
