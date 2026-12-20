# GEH-22 De toestemming voor Drive vastleggen (documentatiemap)

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script meldt aan bij Google met de volle scope `drive`, voor de documentatiemap per project van de module project-documenten.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:drive-docmap` (`package.json:35`), het script `sleutel-drive-docmap.mjs`.
- **Regels:** Het script leest de OAuth-client uit het geheim `google-drive` en stopt als dat er niet is (`sleutel-drive-docmap.mjs:8-10`). Daarna `meldAan` met de scope `drive` en de naam `GEHEIM` uit `docmap/docmap.mjs` (`sleutel-drive-docmap.mjs:13`). Een fout geeft een melding en afsluitcode 1 (`sleutel-drive-docmap.mjs:15`). Het commentaar zegt dat de code alleen het sjabloon leest en kopieert (`sleutel-drive-docmap.mjs:1-3`); `docmap/docmap.mjs` is niet gelezen.
- **Gegevens:** leest `google-drive`; schrijft `google-drive-docmap` (`docmap/docmap.mjs:18`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-drive-docmap.mjs:8` |
| `GEHEIM` | `docmap/docmap.mjs:18` |
