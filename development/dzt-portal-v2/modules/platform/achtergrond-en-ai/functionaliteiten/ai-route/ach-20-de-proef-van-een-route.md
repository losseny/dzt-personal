# ACH-20 De proef van een route

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voordat de stand naar `api` of `bedrock` gaat, stelt de module per model één vaste vraag en bij de API-route ook één vaste zoekvraag met WebSearch. De proef geeft per model `ok` of een foutcode.
- **Stand in v1:** aan; alleen vanaf de opdrachtregel (ACH-21).
- **Wie:** wie op de server een opdrachtregel heeft.
- **Schermen:** geen scherm; uitvoer op de opdrachtregel (`ai-route.mjs:219`).
- **Routes, functie of taak:** geen route; `proef(env, { m, zoek, api })` (`ai-route.mjs:137-166`), `proefUitkomst(ev, { code, api, zoek, tel })` (`ai-route.mjs:169-180`).
- **Regels:**
  - De CLI komt uit de omgevingsvariabele `CLAUDE_BIN`, anders uit `.local/bin` in de thuismap, anders de naam `claude` (`ai-route.mjs:143`).
  - De vraag per model is een vaste tekst die om alleen het woord ok vraagt; de zoekvraag is een vaste tekst met een productnaam (`ai-route.mjs:163-164`).
  - De CLI start zonder gereedschap (of alleen WebSearch), zonder MCP-servers, zonder instellingen van buiten, met alle hooks uit en zonder sessie te bewaren (`ai-route.mjs:148-149`).
  - Na `120e3` milliseconden wordt het proces gestopt met de uitkomst `timeout`; bij meer dan `4e6` tekens uitvoer wordt het proces gestopt (`ai-route.mjs:151-152`).
  - Kan de CLI niet starten, dan is de uitkomst `cli_ontbreekt` (`ai-route.mjs:155`).
  - Bij de API-route moet de CLI melden dat hij `ANTHROPIC_API_KEY` gebruikt, anders `niet_de_sleutel` (`ai-route.mjs:172`).
  - Een foutcode van het proces of een fout in het resultaat geeft `fout_<code>`, met `_api` erachter bij een fout van het resultaat (`ai-route.mjs:173`).
  - Bij de zoekvraag moet er een geslaagd resultaat van WebSearch zijn, anders `zoeken_geweigerd` of `niet_gezocht` (`ai-route.mjs:174-178`).
  - Het antwoord moet het woord ok zijn, anders `ander_antwoord` (`ai-route.mjs:179`).
  - Elke proefaanroep telt via `telModel`; de vraag gaat niet door het privacyfilter (`ai-route.mjs:147`, `ai-route.mjs:171`).
- **Gegevens:** geen tabel; een werkmap `dzt-ai-route` in de tijdelijke map van het systeem (`ai-route.mjs:144-145`).
- **Toets:** `ai-route.mjs:313-328` (alleen `proefUitkomst`); `proef` zelf start de CLI en heeft geen toets.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `proef`, `proefUitkomst` | `ai-route.mjs:137`, `ai-route.mjs:169` |
