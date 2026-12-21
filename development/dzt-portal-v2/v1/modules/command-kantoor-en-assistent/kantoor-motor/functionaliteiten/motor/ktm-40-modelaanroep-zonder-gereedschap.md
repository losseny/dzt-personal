# KTM-40 Modelaanroep zonder gereedschap

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke modelaanroep van het Kantoor (chat, Board, meekijken, actiepunten, Vraag DZT van oktober) loopt via één functie die `claude -p` start zonder tools, zonder MCP en zonder hooks en de tekst woord voor woord doorgeeft. Andere modules gebruiken dezelfde functie.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** het systeem.
- **Schermen:** geen.
- **Routes, functie of taak:** `vraagClaudeStroom` (`kantoor/motor.mjs:81-129`); `heeftGereedschap` (`kantoor/motor.mjs:72`); `KANTOOR_MODEL` (`kantoor/motor.mjs:76`); `pakJson` (`kantoor/motor.mjs:201-205`).
- **Regels:** de init-regel van de CLI moet twee lege lijsten (tools en MCP-servers) bewijzen; anders, of als er tekst komt vóór de init, stopt de aanroep met `kantoor_tools` (`kantoor/motor.mjs:68-73`, `kantoor/motor.mjs:103-106`, `kantoor/motor.mjs:119`). Vaste model-id, geen alias (`kantoor/motor.mjs:75-76`). Standaard hooguit 3 minuten (`kantoor/motor.mjs:81`, `kantoor/motor.mjs:94`). Lege werkmap in de tijdelijke map, prompt via stdin, lagere prioriteit van het proces (`kantoor/motor.mjs:83-92`). Het privacyfilter (`filterStap`) codeert de prompt als het aan staat en zet de codes terug (`kantoor/motor.mjs:79-82`, `kantoor/motor.mjs:108-109`). De route (`metRoute` uit `ai-route.mjs`) kiest de weg en valt terug (`kantoor/motor.mjs:85-86`). Kosten per aanroep via `telModel` (`kantoor/motor.mjs:87`, `kantoor/motor.mjs:110`). Het antwoord is JSON tussen `<<<KANTOOR` en `KANTOOR>>>` (`kantoor/motor.mjs:44`, `kantoor/motor.mjs:201-205`). Een CLI-fout krijgt een code uit `foutSoort` (`kantoor/motor.mjs:120-123`).
- **Gegevens:** geen.
- **Toets:** `kantoor/toets.mjs:1240`.
- **Zekerheid:** `[gecontroleerd]`; wat `metRoute` en `filterStap` doen staat in de module Platform.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vraagClaudeStroom`, `heeftGereedschap`, `vindClaude`, `KANTOOR_MODEL`, `pakJson` | `kantoor/motor.mjs:81`, `kantoor/motor.mjs:72`, `kantoor/motor.mjs:58`, `kantoor/motor.mjs:76`, `kantoor/motor.mjs:201` |
