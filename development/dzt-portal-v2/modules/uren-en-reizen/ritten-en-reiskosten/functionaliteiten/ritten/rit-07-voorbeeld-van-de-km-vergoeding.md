# RIT-07 Voorbeeld van de km-vergoeding

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** terwijl de medewerker km typt, toont het scherm wat de km-vergoeding voor eigen auto op die dag wordt. De server rekent; de medewerker leest de tarieftabel niet.
- **Stand in v1:** aan; geen flag (`ritten.mjs:203-211`).
- **Wie:** `rit.eigen` (`ritten.mjs:204`).
- **Schermen:** Command, het ritvenster (`app.js:1749-1758`); Ritten nalopen (`ritten/schermen.js:52-59`).
- **Routes, functie of taak:** `GET /api/ritvergoeding?datum=&vervoer=eigen_auto&km_hm=` (`ritten.mjs:203`).
- **Regels:**
  - Alleen voor `eigen_auto` (`ritten.mjs:206`).
  - `km_hm` is een geheel getal van 1 tot en met 20000 en `datum` een datum (`ritten.mjs:207`).
  - Het antwoord geeft het bedrag en het tarief per km van die dag, of `null` zonder tarief (`ritten.mjs:208-210`).
  - Command bewaart dit antwoord niet op het toestel (`app.js:5331-5332`).
  - De schermen vragen het 300 ms na de laatste toets (`app.js:1758`, `ritten/schermen.js:59`).
- **Gegevens:** leest `rit_tarief`.
- **Toets:** `toets.mjs:2239`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ritvergoeding'`, `TARIEF_OP`, `kmBedrag` | `ritten.mjs:203`, `ritten.mjs:144`, `ritten.mjs:51` |
