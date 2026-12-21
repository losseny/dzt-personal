# GEH-29 Het geheim van de koppeling op afstand voor Claude maken

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script maakt een willekeurig geheim waarmee `mcp-http.mjs` (de MCP op afstand) zich bij de server meldt als het agent-account "Claude (agent)" en bewaart het in de store. Het geheim verschijnt nooit op het scherm. Met `--nieuw` vervangt het een bestaand geheim.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code. Het commentaar noemt één medewerker die het eenmalig doet (`scripts/sleutel-mcp.mjs:2`; naam niet overgenomen) `[alleen documentatie]`.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:mcp` (`package.json:147`), het script `scripts/sleutel-mcp.mjs`. Opnieuw maken: `npm run sleutel:mcp -- --nieuw` (`scripts/sleutel-mcp.mjs:3`, `scripts/sleutel-mcp.mjs:7`).
- **Regels:** Bestaat het geheim al en is `--nieuw` niet meegegeven, dan schrijft het script niets en meldt het hoe het opnieuw kan (`scripts/sleutel-mcp.mjs:8-9`). Of het geheim bestaat, bepaalt `heeftGeheim`: alleen of het bestand er is (`scripts/sleutel-mcp.mjs:8`, `geheimen.mjs:77`). Anders maakt het een waarde van 32 willekeurige bytes uit `randomBytes`, als `base64url` (`scripts/sleutel-mcp.mjs:4`, `scripts/sleutel-mcp.mjs:11`) en bewaart die met `zetGeheim` onder de naam `mcp-agent` (`scripts/sleutel-mcp.mjs:11`). Mislukt het bewaren, dan toont het de reden uit de store en stopt het met code 1 (`scripts/sleutel-mcp.mjs:12`). Lukt het, dan meldt het "gemaakt" of "vervangen" en zegt het dat de server opnieuw moet starten en dat "Claude (agent)" in Beheer op Actief moet om de koppeling te gebruiken (`scripts/sleutel-mcp.mjs:13`). De server leest het geheim één keer bij de start (`server.mjs:1751-1752`); ook `mcp-http.mjs` leest het bij de start en stopt zonder geheim (`mcp-http.mjs:76-77`). Het commentaar zegt dat na `--nieuw` beide opnieuw moeten starten (`scripts/sleutel-mcp.mjs:3`) `[alleen documentatie]`; de melding van het script noemt alleen de server (`scripts/sleutel-mcp.mjs:13`). Het gebruik hoort bij andere modules (zie [koppelingen](../koppelingen.md)): `mcp-http.mjs` stuurt het mee in de kop `x-dzt-agent` (`mcp-http.mjs:80`). De server bewaart de hash met `sha` (`server.mjs:418`) en herkent het agent-account alleen als de host lokaal is, er geen Cloudflare-koppen zijn en de hash gelijk is via `timingSafeEqual` (`server.mjs:422-423`); anders is de aanvraag van niemand (`server.mjs:424`).
- **Gegevens:** schrijft het geheim `mcp-agent`, in de store als `uren-mcp-agent` (`scripts/sleutel-mcp.mjs:11`, `geheimen.mjs:18`). Geen tabel.
- **Toets:** geen toets gevonden voor het script. De herkenning met een vast proefgeheim staat in toetsen van andere modules (`scherm/toets.mjs:322`, `werk/toets.mjs:343`, `orders/toets.mjs:394`; niet verder gelezen).
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd. Of het geheim in productie bestaat en of het agent-account op Actief staat is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `scripts/sleutel-mcp.mjs:7-14` |
| `heeftGeheim`, `zetGeheim` | `geheimen.mjs:77`, `geheimen.mjs:39` |
| lezen bij de start van de server | `server.mjs:1752` |
| herkenning van het agent-account | `server.mjs:368-374`, `server.mjs:410-424` |
| lezen en meesturen door de MCP op afstand | `mcp-http.mjs:76-80` |
