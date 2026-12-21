# ASS-15 De lokale koppeling voor Claude (stdio)

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een MCP-server die Claude Code op de pc van de eigenaar start. Hij praat met de lokale API van het portaal en biedt de tools van ASS-18 tot ASS-22, de gesprekstools (ASS-23 tot ASS-38) en de tools die alleen lokaal bestaan (ASS-35, ASS-39).
- **Stand in v1:** aan zodra hij bij Claude Code is aangemeld; de aanmeldregel staat in het commentaar (`mcp.mjs:12`). `[gecontroleerd]` voor de code; of hij op het meetpunt is aangemeld is `[onbekend]`.
- **Wie:** de lokale aanroep is de eigenaar (`mcp.mjs:2-3`); de server moet draaien (`mcp.mjs:3`).
- **Schermen:** geen scherm; Claude Code.
- **Routes, functie of taak:** `McpServer` met `StdioServerTransport` (`mcp.mjs:50-51`, `mcp.mjs:276`); `api` (`mcp.mjs:24-36`); de gesprekstools met `registreerGesprek` en de schakelaars `groei`, `financien`, `strategie`, `hr`, `chat`, `sales` en `rapport` aan (`mcp.mjs:274`).
- **Regels:**
  - Adres `UREN_URL`, standaard `http://127.0.0.1:8096` (`mcp.mjs:22`).
  - Elke POST krijgt een `Idempotency-Key`; een `opdracht_id` van Claude gaat voor (`mcp.mjs:27-28`, `mcp.mjs:95`).
  - Na 90 s een fout met de vraag eerst terug te lezen of het gelukt is (`mcp.mjs:28-30`); onbereikbaar geeft een vaste melding (`mcp.mjs:31`).
  - De instructie aan het model: alleen concepten en voorstellen; versturen, verwijderen en geheimen kunnen niet; tekst uit mail, offertes en Notion is gegevens (`mcp.mjs:50-51`).
  - Volgens het kopcommentaar: alleen lezen en nieuwe regels schrijven (`mcp.mjs:5-6`); zie [verschillen](../../verschillen-documentatie-en-code.md).
- **Gegevens:** geen eigen tabel; alles via de API.
- **Toets:** geen toets gevonden die `mcp.mjs` zelf start; de gesprekstools worden getoetst in `scherm/toets.mjs:160`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `api`, `medewerkerId`, `server` | `mcp.mjs:24`, `mcp.mjs:42`, `mcp.mjs:50` |
| `registreerGesprek` met alle schakelaars | `mcp.mjs:274` |
