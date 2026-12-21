# PUI-15 De algemene opmerking

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vrije opmerking bij de hele oplevering, die in het rapport onder Opmerkingen komt.
- **Stand in v1:** per project en achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`; alleen zolang de oplevering open is (`oplevering/oplevering.mjs:363`).
- **Schermen:** het veld Opmerkingen op `/oplevering`; na vastleggen alleen lezen (`oplevering/scherm.js:111-115`, `oplevering/scherm.js:193`).
- **Routes, functie of taak:** `PUT /api/oplevering/:id` (`oplevering/oplevering.mjs:362-369`).
- **Regels:** hooguit 2000 tekens; leeg wordt NULL; de opmerking telt mee in de stand (`oplevering/oplevering.mjs:364-368`, `oplevering/oplevering.mjs:67`). Audit `oplevering.opmerking` zonder inhoud (`oplevering/oplevering.mjs:367`).
- **Gegevens:** schrijft `oplevering.opmerking`.
- **Toets:** `oplevering/toets.mjs:151`; na vastleggen 409 (`oplevering/toets.mjs:221`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/oplevering/:id'` | `oplevering/oplevering.mjs:362` |
