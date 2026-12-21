# ASS-16 De koppeling op afstand (Streamable HTTP)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** dezelfde gesprekstools als lokaal, maar via HTTP voor de Claude-app op de telefoon. Hij luistert alleen op 127.0.0.1 en is van buiten bereikbaar via de tunnel met een eigen Access-app.
- **Stand in v1:** gebouwd; volgens het commentaar niet als dienst ingericht en met de hand te starten (`mcp-http.mjs:4`, `mcp-http.mjs:15`, script `mcp-http` in `package.json:166`). Zonder `mcp.aud` in `config.json` geeft elke aanroep 503 (`mcp-http.mjs:74`, `mcp-http.mjs:78-79`, `mcp-http.mjs:43`). `[gecontroleerd]` voor de code; of hij op het meetpunt draait is `[onbekend]`.
- **Wie:** alleen het e-mailadres van de eigenaar in de Access-JWT (`mcp-http.mjs:44`; adres hard in `mcp-http.mjs:27`, niet overgenomen). Naar het portaal praat hij als het agent-account (ASS-17, `mcp-http.mjs:80`).
- **Schermen:** geen scherm; de Claude-app.
- **Routes, functie of taak:** `POST /` en `POST /mcp` op poort 8097 of `MCP_POORT` (`mcp-http.mjs:26`, `mcp-http.mjs:39-40`); `maakMcpHttp` (`mcp-http.mjs:33-70`).
- **Regels:**
  - Ander pad 404, andere methode 405, geen JSON 415 (`mcp-http.mjs:39-41`).
  - Keuring niet bereikbaar 503, een ander adres 401 (`mcp-http.mjs:43-44`).
  - De koppen met tokens en cookies worden weggehaald voordat de SDK ze ziet (`mcp-http.mjs:29`, `mcp-http.mjs:45`).
  - Een body hooguit 15 000 000 bytes, pas na de aanmelding gelezen (`mcp-http.mjs:47-48`).
  - Hooguit 120 verzoeken per 10 minuten, per bericht geteld (een batch telt elk bericht), pas na de aanmelding; daarboven 429 met `retry-after` (`mcp-http.mjs:33`, `mcp-http.mjs:51-56`). De teller staat in het geheugen van het proces (`mcp-http.mjs:52`).
  - Per verzoek een nieuwe server en transport, JSON-antwoord, geen sessie (`mcp-http.mjs:58-64`).
  - In het log alleen de MCP-methode en de toolnaam (`mcp-http.mjs:57`).
  - Bij de start: `mcp.aud` mag niet gelijk zijn aan de AUD van de mensen-app; zonder het geheim `mcp-agent` start hij niet (`mcp-http.mjs:75-77`).
  - De tools van groei, financiën, strategie, HR, chat, sales en rapporten worden hier niet geregistreerd (`mcp-http.mjs:60`, `mcp-tools.mjs:69`).
- **Gegevens:** geen tabel.
- **Toets:** `scherm/toets.mjs:331` (Access-keuring, alleen POST, dezelfde tools).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakMcpHttp`, de start | `mcp-http.mjs:33`, `mcp-http.mjs:72-83` |
| `WEG` (weggehaalde koppen) | `mcp-http.mjs:29` |
