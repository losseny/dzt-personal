# GEH-25 De leessleutel van Notion vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt de sleutel van de lees-integratie, leest er alle drie de bronnen mee en bewaart hem als dat lukt.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:notion` (`package.json:30`), het script `sleutel-notion.mjs`.
- **Regels:** De invoer die verborgen moet blijven wordt niet op het scherm herhaald: het script vervangt `_writeToOutput` van `readline` zodat alleen de vraag verschijnt (`sleutel-notion.mjs:11`). Een lege invoer: niets bewaard (`sleutel-notion.mjs:18`). Het script leest elke bron uit `NOTION_BRONNEN`, ook `deal`, met `leesNotionBron` zonder `db` (`sleutel-notion.mjs:19-21`) en toont per type het aantal rijen (`sleutel-notion.mjs:22`). Mislukt één bron, dan stopt het zonder te bewaren (`sleutel-notion.mjs:23-26`). Daarna bewaart het de sleutel als `notion-lezen` (`sleutel-notion.mjs:28`). De slotmelding verwijst naar Beheer › Koppelingen (`sleutel-notion.mjs:30`).
- **Gegevens:** schrijft het geheim `notion-lezen`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-notion.mjs:16` |
