# PRV-07 Fit: het trainingsplan inlezen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een trainingsplan (programma, weken, trainingen, sjablonen en agendakoppelingen) in de opslag zetten. Zonder plan kan Fit
  niets tonen (PRV-03).
- **Stand in v1:** geen ingang buiten toets en proef. De functie `seed` bestaat, maar wordt in de repo alleen aangeroepen door
  `fit/toets.mjs:59` en `scripts/proef.mjs:286`. De import uit het oude CC is op 20 november 2026 weggehaald (`scripts/fit.mjs:4`).
  `deleteProgram` (`fit/opslag.mjs:144-146`) wordt nergens aangeroepen.
- **Wie:** geen route; wie code op de server draait.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `seed` (`fit/opslag.mjs:41-64`), `validateSeed` (`fit/kern.mjs:23-62`); het proefplan `maakProefplan`
  (`fit/proefplan.mjs:40-97`).
- **Regels:**
  - `format_version` 2 en privacy `owner_only` (`fit/kern.mjs:24`); weken sluiten op elkaar aan en eindigen op de einddatum
    (`fit/kern.mjs:30-36`); hooguit 200 trainingen (`fit/kern.mjs:28`).
  - Een plan mag geen voltooiingen of metingen bevatten (`fit/kern.mjs:42`, `fit/kern.mjs:57`).
  - Een tweede plan met dezelfde sleutel en een andere inhoud geeft 409 `DIFFERENT_SEED_REQUIRES_REVIEW` (`fit/opslag.mjs:48-49`).
  - Een agenda-afspraak hoort bij precies één training (`fit/opslag.mjs:56-60`).
  - De sleutel van het programma staat hard in de code en bevat een naam (`fit/opslag.mjs:7`, namen niet overgenomen).
- **Gegevens:** schrijft `personal_fit.programs`, `sessions`, `calendar_links`.
- **Toets:** `fit/toets.mjs:55`.
- **Zekerheid:** `[gecontroleerd]` voor de code; hoe het plan in productie is gekomen, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `seed`, `deleteProgram` | `fit/opslag.mjs:41`, `fit/opslag.mjs:144` |
| `validateSeed` | `fit/kern.mjs:23` |
| `maakProefplan` | `fit/proefplan.mjs:40` |
