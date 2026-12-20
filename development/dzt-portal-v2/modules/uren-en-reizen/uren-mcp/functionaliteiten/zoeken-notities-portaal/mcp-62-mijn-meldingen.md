# MCP-62 mijn_meldingen: je eigen meldingen en hun stand

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest de eigen meldingen van de collega en hoe ver ze zijn.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.portaal` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1342-mcp-groepen-team.sql:8`). De stand in productie is `[onbekend]`.
- **Wie:** iedereen in de kring (`urenmcp/mcp.mjs:77`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `mijn_meldingen` (`urenmcp/mcp.mjs:1458-1460`), functie `mijnMeldingen` (`urenmcp/mcp.mjs:522-527`); roept `GET /api/feedback` aan (`urenmcp/mcp.mjs:524`, `kantoor/feedback.mjs:159`).
- **Regels:** De tool keurt eerst zelf (`groep`, `urenmcp/mcp.mjs:127-132`): het account zit in de kring (`urenmcp/mcp.mjs:120`), `uren.mcp` staat aan (`urenmcp/mcp.mjs:129`), het recht van de groep klopt (`urenmcp/mcp.mjs:130`, `urenmcp/mcp.mjs:76-78`) en de vlag van de groep staat aan (`urenmcp/mcp.mjs:131`). Alleen het deel `mijn` van het antwoord van de route (`urenmcp/mcp.mjs:525`). Per melding: id, datum, scherm, tekst, fase, versie en zo nodig `uitleg` (`urenmcp/mcp.mjs:525-526`).
- **Gegevens:** geen eigen SQL.
- **Toets:** `urenmcp/toets.mjs:724-725`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mijnMeldingen` | `urenmcp/mcp.mjs:522` |
