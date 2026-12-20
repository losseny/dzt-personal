# ACH-16 De route laden bij de start en elke tien minuten

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server leest de gewenste stand uit de instelling `ai.route` en de sleutels uit de geheimenstore, zet daarmee de route van het proces en meldt het als de gevraagde route geen sleutel heeft.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** geen eigen scherm; de taak `ai-route` staat in ACH-13.
- **Routes, functie of taak:** geen route; de taak `ai-route` met interval `10 * 60e3` en één ronde bij de start (`server.mjs:1749-1750`); functie `laadRoute(db, { lees, log })` (`ai-route.mjs:114-131`).
- **Regels:**
  - De instelling heeft de velden `stand`, `vorige`, `regio` en `modellen` (`ai-route.mjs:6`, `ai-route.mjs:115`, `ai-route.mjs:122`).
  - Bij de stand `bedrock` worden de geheimen `bedrock` en `anthropic` gelezen, bij `api` alleen `anthropic`, bij `max` en `uit` geen (`ai-route.mjs:116-121`).
  - Een fout bij het lezen van een geheim telt als geen sleutel; alleen de code wordt onthouden, afgekapt op 40 tekens (`ai-route.mjs:119-120`).
  - Wijkt de stand van het proces af van de gevraagde stand, dan geeft de ronde `geen_sleutel` terug (`ai-route.mjs:124`, `ai-route.mjs:130`).
  - `geen_sleutel` begint met `geen_` en telt daardoor in het register als fout (`achtergrond.mjs:29`).
  - De terugval op `max` komt één keer per wisseling in het serverlog, met de code en de opdracht om het te herstellen; ook het herstel komt één keer in het log (`ai-route.mjs:125-129`).
  - Anders is het antwoord de stand zelf: `max`, `api`, `bedrock` of `uit` (`ai-route.mjs:130`).
- **Gegevens:** leest `instelling` (sleutel `ai.route`); leest geheimen via `leesGeheim` (`ai-route.mjs:110`).
- **Toets:** `ai-route.mjs:295-311`.
- **Zekerheid:** `[gecontroleerd]`. `geheimen.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laadRoute`, `leesSleutel` | `ai-route.mjs:114`, `ai-route.mjs:110` |
| De taak `ai-route` | `server.mjs:1749` |
