# MCP-45 Kennissuggesties bij een ticket of taak

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bij het lezen van een ticket of projecttaak noemt de koppeling hooguit drie procedures uit de kennisbank die bij de titel en de omschrijving passen.
- **Stand in v1:** achter de flags `uren.mcp` en `mcp.kennis` (beide beginwaarde `false`; `migraties/1111-uren-mcp.sql:8-9`, `migraties/1112-mcp-groepen.sql:6`). De stand in productie is `[onbekend]`. De suggesties verschijnen in `werk_lezen`, dat zelf achter `mcp.werk` staat.
- **Wie:** wie `werk_lezen` mag en de groep kennis heeft (`urenmcp/mcp.mjs:194`).
- **Schermen:** geen scherm in het portaal; de tool staat in `tools/list` van de koppeling in Claude (het veld `kennis_suggesties` in het antwoord van `werk_lezen`).
- **Routes, functie of taak:** `kennisBij` (`urenmcp/mcp.mjs:192-199`), `kennisVoor` (`urenmcp/kenniszoek.mjs:136-139`); aangeroepen in `werkLezen` (`urenmcp/mcp.mjs:553`, `urenmcp/mcp.mjs:566`).
- **Regels:** Zonder het recht of de vlag van de groep kennis: geen suggesties (`urenmcp/mcp.mjs:194`). Een fout bij het ophalen of zoeken geeft geen suggesties en geen fout in `werk_lezen` (`urenmcp/mcp.mjs:193`, `urenmcp/mcp.mjs:198`). De vraag is de titel plus de eerste 300 tekens van de tekst (`urenmcp/kenniszoek.mjs:137`). Minstens twee zoekwoorden moeten passen (bij één zoekwoord één) en de score is minstens `SUGGESTIE_MIN = 5` (`urenmcp/kenniszoek.mjs:135`, `urenmcp/kenniszoek.mjs:137`, `urenmcp/kenniszoek.mjs:99`). Hooguit drie, elk met id, titel, status, score, de reden en zo nodig `let_op` (`urenmcp/kenniszoek.mjs:136-138`). Elke aanroep haalt alle artikelen op via `GET /api/learningkennis` (`urenmcp/mcp.mjs:195`).
- **Gegevens:** geen eigen SQL; leest `feature_flag` via `vlag` (`urenmcp/mcp.mjs:194`).
- **Toets:** `urenmcp/toets.mjs:381-390`; `urenmcp/toets-kenniszoek.mjs:61-69`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kennisBij` | `urenmcp/mcp.mjs:192` |
| `kennisVoor`, `SUGGESTIE_MIN` | `urenmcp/kenniszoek.mjs:135-136` |
