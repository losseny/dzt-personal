# GEH-20 De toestemming voor Drive lezen vastleggen

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script meldt aan bij Google met de scope `drive.readonly`, voor de kopie van projectdocumenten.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:drive-lezen` (`package.json:33`), het script `sleutel-drive-lezen.mjs`.
- **Regels:** Het script leest de OAuth-client uit het geheim `google-drive`; bestaat dat niet, dan verwijst het naar `npm run sleutel:drive` en stopt (`sleutel-drive-lezen.mjs:8-10`). Daarna `meldAan` met de scope `drive.readonly` en de naam `LEES_GEHEIM` (`sleutel-drive-lezen.mjs:13`). Een fout geeft een melding en afsluitcode 1 (`sleutel-drive-lezen.mjs:15`). De melding na afloop noemt vijf minuten (`sleutel-drive-lezen.mjs:14`); de taak `document-kopie` van een andere module draait met `5 * 60e3` (`server.mjs:1945`).
- **Gegevens:** leest `google-drive`; schrijft `google-drive-lezen` (`documenten/routes.mjs:18`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-drive-lezen.mjs:8` |
| `LEES_GEHEIM` | `documenten/routes.mjs:18` |
