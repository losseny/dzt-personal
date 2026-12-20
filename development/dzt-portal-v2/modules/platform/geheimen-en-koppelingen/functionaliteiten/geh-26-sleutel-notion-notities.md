# GEH-26 De schrijfsleutel van Notion voor notities vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt de sleutel van de integratie voor notities, beproeft hem bij Notion en bewaart hem.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:notion-notities` (`package.json:80`), het script `sleutel-notion-schrijven.mjs`.
- **Regels:** De invoer die verborgen moet blijven wordt niet op het scherm herhaald: het script vervangt `_writeToOutput` van `readline` zodat alleen de vraag verschijnt (`sleutel-notion-schrijven.mjs:12`). Een lege invoer: niets bewaard (`sleutel-notion-schrijven.mjs:19`). Het script vraagt `/v1/users/me` op bij `api.notion.com` met `notion-version` `2025-09-03` (`sleutel-notion-schrijven.mjs:20`). Een weigering: niets bewaard (`sleutel-notion-schrijven.mjs:21`). De aanvraag heeft geen opvang voor een netwerkfout (`sleutel-notion-schrijven.mjs:20`). Bewaard onder de naam `SLEUTEL` uit `notion-notities.mjs` (`sleutel-notion-schrijven.mjs:22`). De slotmelding noemt twee minuten (`sleutel-notion-schrijven.mjs:24`); de ronde van de module notities is niet gelezen `[onbekend]`.
- **Gegevens:** schrijft het geheim `notion-schrijven` (`notion-notities.mjs:18`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-notion-schrijven.mjs:17` |
| `SLEUTEL` | `notion-notities.mjs:18` |
