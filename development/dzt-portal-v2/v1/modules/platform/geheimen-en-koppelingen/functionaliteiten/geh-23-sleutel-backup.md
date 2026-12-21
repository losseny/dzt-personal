# GEH-23 De wachtwoordzin van de back-up vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt twee keer een wachtwoordzin en bewaart die als geheim voor de versleutelde back-up.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:backup` (`package.json:38`), het script `sleutel-backup.mjs`.
- **Regels:** De invoer die verborgen moet blijven wordt niet op het scherm herhaald: het script vervangt `_writeToOutput` van `readline` zodat alleen de vraag verschijnt (`sleutel-backup.mjs:9`). De twee invoeren moeten gelijk zijn; anders niets bewaard (`sleutel-backup.mjs:16-18`). Zonder spaties aan de randen moet de zin minstens 16 tekens hebben (`sleutel-backup.mjs:19`). Bewaard wordt de zin zoals getypt, onder de naam `backup-zin` (`sleutel-backup.mjs:20`). Het script zegt de zin ook in het wachtwoordbeheer te zetten (`sleutel-backup.mjs:15`, `sleutel-backup.mjs:22`).
- **Gegevens:** schrijft het geheim `backup-zin`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-backup.mjs:14` |
