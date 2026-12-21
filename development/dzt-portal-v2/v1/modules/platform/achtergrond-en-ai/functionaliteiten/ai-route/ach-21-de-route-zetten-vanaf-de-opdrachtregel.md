# ACH-21 De route zetten vanaf de opdrachtregel

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `npm run airoute -- <opdracht>` leest of zet iemand op de server de stand van de AI-route, bewaart een sleutel of draait de proef.
- **Stand in v1:** aan.
- **Wie:** wie op de server een opdrachtregel heeft; het script opent de database met de rol `eigenaar` (`ai-route.mjs:217`).
- **Schermen:** geen scherm; de opdrachtregel (`package.json:126`).
- **Routes, functie of taak:** geen route; het blok voor de opdrachtregel in `ai-route.mjs:193-248`, met `verborgen` voor invoer die niet wordt getoond (`ai-route.mjs:184-191`).
- **Regels:**
  - `stand` (ook zonder opdracht): toont de stand en of de twee sleutels aanwezig zijn, nooit een sleutel (`ai-route.mjs:194`, `ai-route.mjs:244-246`).
  - `sleutel`: vraagt de Bedrock-sleutel verborgen, weigert minder dan 20 tekens en bewaart hem in het geheim `bedrock` (`ai-route.mjs:196-202`).
  - `api`: vraagt de API-sleutel verborgen; leeg betekent de bewaarde sleutel opnieuw proeven. Een sleutel die niet op het patroon `sk-ant-` met minstens 20 tekens past wordt geweigerd. De sleutel komt in het geheim `anthropic`. Daarna de proef per model en met WebSearch; alleen als alles `ok` is gaat de stand naar `api` (`ai-route.mjs:204-215`, `ai-route.mjs:225-228`).
  - `proef`: draait de proef op Bedrock zonder de stand te wijzigen. `bedrock`: dezelfde proef en bij alles `ok` de stand naar `bedrock` (`ai-route.mjs:232-239`).
  - `model <alias> <id>`: zet voor `haiku`, `sonnet` of `opus` een andere Bedrock-id; de id moet passen op kleine letters, cijfers, punt, dubbele punt en streepje, 5 tot 100 tekens (`ai-route.mjs:229-231`).
  - `max`: zet de stand op `max` zonder proef (`ai-route.mjs:240`).
  - `uit`: zet de stand op `uit` en bewaart de stand van daarvoor in `vorige`. `aan`: zet de stand terug naar `vorige` of `max`; staat de AI niet uit, dan alleen een melding (`ai-route.mjs:223-224`, `ai-route.mjs:241-242`).
  - De server neemt een nieuwe stand over bij de volgende ronde van ACH-16 (`ai-route.mjs:246`).
- **Gegevens:** schrijft `instelling` (sleutel `ai.route`); schrijft geheimen via `zetGeheim` (`ai-route.mjs:195`, `ai-route.mjs:218`).
- **Toets:** geen toets gevonden voor het blok van de opdrachtregel.
- **Zekerheid:** `[gecontroleerd]`. `geheimen.mjs` en `db.mjs` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok voor de opdrachtregel | `ai-route.mjs:193` |
| `verborgen` | `ai-route.mjs:184` |
| Het script `airoute` | `package.json:126` |
