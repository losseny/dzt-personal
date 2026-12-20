# GEH-19 De toestemming voor Drive vastleggen (back-up)

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script vraagt de gegevens van een OAuth-client en meldt aan bij Google met de scope `drive.file`, voor de back-up.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:drive` (`package.json:32`), het script `sleutel-drive.mjs`.
- **Regels:** Het script vraagt het Client-ID zichtbaar en het Client-secret onzichtbaar (`sleutel-drive.mjs:15-16`). De invoer die verborgen moet blijven wordt niet op het scherm herhaald: het script vervangt `_writeToOutput` van `readline` zodat alleen de vraag verschijnt (`sleutel-drive.mjs:9`). Het Client-ID moet eindigen op `.apps.googleusercontent.com` en het secret mag niet leeg zijn; anders stopt het zonder iets te bewaren (`sleutel-drive.mjs:17`). Daarna `meldAan` met de standaardscope en standaardnaam (`sleutel-drive.mjs:19`, zie [GEH-11](geh-11-aanmelden-bij-google.md)). Een fout geeft een melding en afsluitcode 1 (`sleutel-drive.mjs:21-23`).
- **Gegevens:** schrijft het geheim `google-drive` (`drive.mjs:24`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-drive.mjs:14` |
| het npm-commando | `package.json:32` |
