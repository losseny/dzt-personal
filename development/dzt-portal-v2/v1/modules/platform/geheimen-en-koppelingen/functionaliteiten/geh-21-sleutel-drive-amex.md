# GEH-21 De toestemming voor Drive vastleggen (AMEX-overzicht)

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script meldt aan bij Google met de volle scope `drive`, voor het AMEX-overzicht dat de module bank-en-amex in een bestaande map zet.
- **Stand in v1:** aan.
- **Wie:** wie het script op de server draait onder het Windows-account van de dienst; geen recht in de code.
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `npm run sleutel:drive-amex` (`package.json:34`), het script `sleutel-drive-amex.mjs`.
- **Regels:** Het script leest de OAuth-client uit het geheim `google-drive` en stopt als dat er niet is (`sleutel-drive-amex.mjs:9-11`). Daarna `meldAan` met de scope `drive` en de naam `DRIVE_GEHEIM` (`sleutel-drive-amex.mjs:14`). Een fout geeft een melding en afsluitcode 1 (`sleutel-drive-amex.mjs:16`). Het commentaar en de melding noemen de map van een medewerker (`sleutel-drive-amex.mjs:1`, `sleutel-drive-amex.mjs:12`; namen niet overgenomen). Wat de code met dit token doet staat in `amex/amex.mjs` (niet gelezen).
- **Gegevens:** leest `google-drive`; schrijft `google-drive-amex` (`amex/amex.mjs:331`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` door lezen; niet uitgevoerd.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het script | `sleutel-drive-amex.mjs:9` |
| `DRIVE_GEHEIM` | `amex/amex.mjs:331` |
