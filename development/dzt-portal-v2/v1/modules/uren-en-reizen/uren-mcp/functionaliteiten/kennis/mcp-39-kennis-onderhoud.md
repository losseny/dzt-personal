# MCP-39 kennis_onderhoud: welke artikelen aandacht vragen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest welke artikelen in de kennisbank ongetest, oud of mager zijn, met de telling over de hele kennisbank.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.kennis` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `kennis_onderhoud` (`urenmcp/mcp.mjs:1302-1307`), functie `kennisOnderhoud` (`urenmcp/mcp.mjs:928-932`), `onderhoud` en `aandacht` (`urenmcp/kenniszoek.mjs:170-184`, `urenmcp/kenniszoek.mjs:148-154`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). `ongetest`: de status is niet die van `GEVERIFIEERD` (`urenmcp/kenniszoek.mjs:47`, `urenmcp/kenniszoek.mjs:150`). `oud`: langer dan `OUD_DAGEN = 365` dagen niet bewerkt (`urenmcp/kenniszoek.mjs:48`, `urenmcp/kenniszoek.mjs:151`). `mager`: geen oplossing en minder dan `MAGER_TEKENS = 200` tekens inhoud zonder beeldverwijzingen (`urenmcp/kenniszoek.mjs:49`, `urenmcp/kenniszoek.mjs:152`). De lijst is gesorteerd op het aantal codes, dan op het oudst bewerkt, dan op titel; hooguit 25 (`urenmcp/kenniszoek.mjs:170`, `urenmcp/kenniszoek.mjs:178`). Met `soort` alleen de artikelen met die code; de telling blijft over alles (`urenmcp/kenniszoek.mjs:175-176`). De dag van vandaag komt uit de klok van de server in UTC (`urenmcp/kenniszoek.mjs:142`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:375-380`; `urenmcp/toets-kenniszoek.mjs:71-90`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisOnderhoud` | `urenmcp/mcp.mjs:928` |
| `onderhoud`, `aandacht`, `metLetOp` | `urenmcp/kenniszoek.mjs:170`, `urenmcp/kenniszoek.mjs:148`, `urenmcp/kenniszoek.mjs:161` |
