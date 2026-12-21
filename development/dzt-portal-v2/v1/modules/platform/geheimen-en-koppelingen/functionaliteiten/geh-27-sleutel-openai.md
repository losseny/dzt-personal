# GEH-27 De sleutel van OpenAI vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt de sleutel van OpenAI voor het uitschrijven in de Content Hub, beproeft hem en bewaart hem.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:openai` (`package.json:153`), het script `sleutel-openai.mjs`.
- **Regels:** De invoer die verborgen moet blijven wordt niet op het scherm herhaald: het script vervangt `_writeToOutput` van `readline` zodat alleen de vraag verschijnt (`sleutel-openai.mjs:7-8`). De sleutel moet passen op `^sk-[A-Za-z0-9_-]{20,}$`; anders niets bewaard (`sleutel-openai.mjs:11`). Het script vraagt het model `whisper-1` op bij `api.openai.com` (`sleutel-openai.mjs:12`). Geen verbinding of status 401: niets bewaard (`sleutel-openai.mjs:14`). Status 403 telt als goed, volgens het commentaar omdat een sleutel met alleen Audio de modellenlijst niet mag lezen (`sleutel-openai.mjs:13`). Bewaard als `openai` (`sleutel-openai.mjs:15`). De taak `content` van een andere module leest dit geheim (`server.mjs:2312`).
- **Gegevens:** schrijft het geheim `openai`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-openai.mjs:9` |
