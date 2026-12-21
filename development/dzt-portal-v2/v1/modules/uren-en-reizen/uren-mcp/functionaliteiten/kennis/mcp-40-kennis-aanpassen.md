# MCP-40 kennis_aanpassen: een aanvulling in een bestaande procedure verwerken

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude geeft een aanvulling op één bestaande procedure door; de route van Learning verwerkt de tekst in het artikel.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.kennis` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_aanpassen` (`urenmcp/mcp.mjs:1308-1313`), functie `kennisAanpassen` (`urenmcp/mcp.mjs:933-938`); roept `POST /api/learningkennisaanpassen` aan (`urenmcp/mcp.mjs:936`, `learning/kennis-aanpassen.mjs:143`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). De tekst is 10 tot 20.000 tekens; het id heeft 32 hexadecimale tekens (`urenmcp/mcp.mjs:1312`). `getest` gaat alleen als `true` door als het letterlijk `true` is (`urenmcp/mcp.mjs:936`). De actie loopt door `schrijf` zonder `opdracht_id`; audit `mcp.kennis_aanpassen` met `getest` (`urenmcp/mcp.mjs:935`). Van de inhoud in het antwoord komen de eerste 20.000 tekens terug (`urenmcp/mcp.mjs:937`). De grens van tien per persoon per dag en het verwerken door een model staan in de beschrijving (`urenmcp/mcp.mjs:1309-1311`); ze horen bij de route en zijn hier niet gecontroleerd.
- **Gegevens:** schrijft `audit_event`; het artikel schrijft de route.
- **Toets:** `urenmcp/toets.mjs:408`.
- **Zekerheid:** `[gecontroleerd]` voor de tool; `learning/kennis-aanpassen.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisAanpassen` | `urenmcp/mcp.mjs:933` |
