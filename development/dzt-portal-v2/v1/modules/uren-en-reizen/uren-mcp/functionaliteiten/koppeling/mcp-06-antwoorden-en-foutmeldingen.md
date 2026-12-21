# MCP-06 Antwoorden en foutmeldingen naar Claude

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een tool geeft zijn uitkomst als tekst met JSON terug. Een fout komt terug als een korte zin, zonder technische details.
- **Stand in v1:** aan (`urenmcp/mcp.mjs:1054-1063`).
- **Wie:** elke gebruiker van de koppeling.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `antwoord` (`urenmcp/mcp.mjs:1054`), `tekstVan` (`urenmcp/mcp.mjs:1056-1059`), `doe` (`urenmcp/mcp.mjs:1060`), `doeKort` (`urenmcp/mcp.mjs:1062-1063`), `melding` (`urenmcp/mcp.mjs:169-173`).
- **Regels:** `doe` geeft JSON met een inspringing van één spatie (`urenmcp/mcp.mjs:1054`, `urenmcp/mcp.mjs:1060`). `doeKort` geeft tekst zoals hij is, of JSON zonder lege velden en zonder inspringen via `compact` uit `klanten/feiten.mjs` (`urenmcp/mcp.mjs:1062`, `urenmcp/mcp.mjs:56`). Het wordt gebruikt bij `werk_lezen` (`urenmcp/mcp.mjs:1145`), `project_lezen` (`urenmcp/mcp.mjs:1239`) en `klant_feiten` (`urenmcp/mcp.mjs:1405`). Een fout van het type `Fout` komt terug met zijn eigen tekst. De tekst `onbekend` wordt vervangen door een zin die drie oorzaken noemt: niet gevonden, niet voor dit account of in het portaal uit (`urenmcp/mcp.mjs:1058`). Elke andere fout geeft `serverfout`; in het log staat alleen de foutcode (`urenmcp/mcp.mjs:1057`). Bij de uren-tools vertaalt `melding` de databasecode `23514` naar "dit ligt vast of de waarde klopt niet" en elke andere onbekende fout naar "kon niet schrijven" (`urenmcp/mcp.mjs:169-173`).
- **Gegevens:** geen.
- **Toets:** geen eigen blok; de toets leest de foutteksten per tool (bijvoorbeeld `urenmcp/toets.mjs:85`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `doe`, `doeKort`, `tekstVan`, `antwoord` | `urenmcp/mcp.mjs:1054-1063` |
| `melding` | `urenmcp/mcp.mjs:169` |
| `compact` | `klanten/feiten.mjs` (niet gelezen) |
