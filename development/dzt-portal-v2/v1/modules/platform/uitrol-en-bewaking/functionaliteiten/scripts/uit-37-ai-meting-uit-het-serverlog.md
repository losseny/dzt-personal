# UIT-37 AI-meting uit het serverlog

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `node scripts/ai-meting.mjs [dagen]` telt de regels `ai-meting` uit de serverlogs op: per dag, per model en per taak het aantal aanroepen, de tokens en de rekenwaarde in dollars, met daaronder cijfers van het privacyfilter.
- **Stand in v1:** aan.
- **Wie:** wie een terminal heeft op de server.
- **Schermen:** geen scherm; tabellen in de console.
- **Routes, functie of taak:** geen route; het script `scripts/ai-meting.mjs`.
- **Regels:**
  - Zonder argument de laatste 7 dagen (`scripts/ai-meting.mjs:5-6`).
  - Leest alleen `logs/server-JJJJ-MM-DD.log` (UIT-03); schrijft niets (`scripts/ai-meting.mjs:2`, `scripts/ai-meting.mjs:22-28`).
  - Een regel wordt gelezen als paren `sleutel=waarde` na het woord `ai-meting` (`scripts/ai-meting.mjs:24-26`).
  - De slotregel geeft het totaal, het gemiddelde per dag en dat gemiddelde keer 30 als raming per maand (`scripts/ai-meting.mjs:35-36`).
  - De regels zelf schrijft `meetRegel` in `achtergrond.mjs` (module achtergrond-en-ai) (`scripts/ai-meting.mjs:2`).
  - Omdat het serverlog 14 dagen blijft (UIT-03), kan het script niet verder terug dan dat.
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het inlezen en tellen | `scripts/ai-meting.mjs:8-29` |
| Het deel van het privacyfilter | `scripts/ai-meting.mjs:10-21`, `scripts/ai-meting.mjs:38-42` |
