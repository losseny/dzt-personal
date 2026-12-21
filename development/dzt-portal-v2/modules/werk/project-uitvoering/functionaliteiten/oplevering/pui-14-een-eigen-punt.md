# PUI-14 Een eigen punt toevoegen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de collega zet een punt erbij dat geen taak of offerteregel is.
- **Stand in v1:** per project en achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`; alleen zolang de oplevering open is (`oplevering/oplevering.mjs:352`).
- **Schermen:** Punt toevoegen op `/oplevering` (`oplevering/scherm.js:101-109`, `oplevering/scherm.js:185`).
- **Routes, functie of taak:** `POST /api/oplevering/:id/punten` (`oplevering/oplevering.mjs:351-360`).
- **Regels:**
  - Titel verplicht, hooguit 300 tekens; groep hooguit 80 tekens, standaard `Extra punten` (`oplevering/oplevering.mjs:353-354`, `oplevering/oplevering.mjs:34`, `oplevering/oplevering.mjs:357`).
  - Hooguit 100 eigen punten per project (`oplevering/oplevering.mjs:37`, `oplevering/oplevering.mjs:355`).
  - De sleutel is `hand:` plus het volgende nummer van de reeks (`oplevering/oplevering.mjs:356`).
  - Een eigen punt kan uit het rapport, niet weg (de app heeft geen DELETE, `migraties/1229-oplevering.sql:47`).
  - Audit `oplevering.punt_erbij` (`oplevering/oplevering.mjs:358`).
- **Gegevens:** schrijft `oplevering_punt`.
- **Toets:** `oplevering/toets.mjs:147-150`; na vastleggen 409 (`oplevering/toets.mjs:220`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/oplevering/:id/punten'`, `MAX_EIGEN`, `EIGEN_GROEP` | `oplevering/oplevering.mjs:351`, `oplevering/oplevering.mjs:37`, `oplevering/oplevering.mjs:34` |
