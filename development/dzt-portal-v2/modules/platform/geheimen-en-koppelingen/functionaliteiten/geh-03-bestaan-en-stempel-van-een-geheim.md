# GEH-03 Nagaan of een geheim bestaat en wanneer het is geschreven

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** code op de server vraagt of een geheim bestaat en wanneer het bestand voor het laatst is geschreven, zonder te ontsleutelen.
- **Stand in v1:** aan.
- **Wie:** geen recht in de code; code op de server.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `heeftGeheim(n)` (`geheimen.mjs:77`) en `stempelGeheim(n)` (`geheimen.mjs:79`).
- **Regels:** `heeftGeheim` kijkt alleen of het bestand bestaat (`geheimen.mjs:77`). `stempelGeheim` geeft de wijzigingstijd in milliseconden of `null` als het bestand er niet is (`geheimen.mjs:79`). `toegang` in `drive.mjs` gebruikt de stempel om te zien of een onthouden token nog geldt (`drive.mjs:64-65`). `server.mjs` gebruikt `heeftGeheim` voor de taak `webaanvraag` van een andere module (`server.mjs:2215`).
- **Gegevens:** Bestanden `uren-<naam>.dpapi` in de map `ketting\geheimen` onder `%LOCALAPPDATA%` (`geheimen.mjs:15`, `geheimen.mjs:18-20`); geen tabel.
- **Toets:** geen toets gevonden voor deze twee functies.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `heeftGeheim`, `stempelGeheim` | `geheimen.mjs:77`, `geheimen.mjs:79` |
