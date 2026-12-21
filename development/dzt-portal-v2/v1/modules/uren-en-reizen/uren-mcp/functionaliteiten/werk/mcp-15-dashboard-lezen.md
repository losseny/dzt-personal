# MCP-15 dashboard_lezen: je werk in één oogopslag

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest een korte ranglijst van het eigen werk: de belangrijkste punten als regels en de rest als tellers.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.werk` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:5`). De stand in productie is `[onbekend]`. Zie de regel over `lees` hieronder: de aanroep in de code verwijst naar een naam die op die plek niet bestaat.
- **Wie:** de kring met `werk.gebruiken` of `werk.eigen` (`urenmcp/mcp.mjs:76`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude
- **Routes, functie of taak:** tool `dashboard_lezen` (`urenmcp/mcp.mjs:1121-1125`); roept `werkDashboard` uit `vandaag/dashboard.mjs:52` aan met de uitkomst van `GET /api/mijnwerk` (`urenmcp/mcp.mjs:1125`).
- **Regels:** `top` is 1 tot 25; zonder waarde geldt de standaard van `werkDashboard` (`urenmcp/mcp.mjs:1124-1125`). De tool heeft geen functie in `maakUrenTools`: de registratie roept `lees(...)` rechtstreeks aan (`urenmcp/mcp.mjs:1125`). `lees` is een constante binnen `maakUrenTools` (`urenmcp/mcp.mjs:176`, functie van `urenmcp/mcp.mjs:119` tot `urenmcp/mcp.mjs:1052`); `registreerGroepen` staat daarbuiten (`urenmcp/mcp.mjs:1115`). Uit het lezen van de code volgt dat de aanroep een fout geeft die `doe` omzet in `serverfout` (`urenmcp/mcp.mjs:1056-1060`). Dit is niet uitgevoerd `[onbekend]`. Anders dan de andere tools van de groep roept de registratie `groep(ik, 'werk')` niet aan; de keuring zou die van de route `GET /api/mijnwerk` zijn (`urenmcp/mcp.mjs:1125`).
- **Gegevens:** geen eigen SQL.
- **Toets:** alleen de naam in de lijst van `tools/list` (`urenmcp/toets.mjs:193`); de tool wordt in `urenmcp/toets.mjs` niet aangeroepen. `vandaag/toets.mjs:214` toetst `werkDashboard` zelf.
- **Zekerheid:** `[gecontroleerd]` voor wat er staat; of de tool in productie een antwoord geeft, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de registratie | `urenmcp/mcp.mjs:1121-1125` |
| `lees` | `urenmcp/mcp.mjs:176` |
| `werkDashboard` | `vandaag/dashboard.mjs:52` |
