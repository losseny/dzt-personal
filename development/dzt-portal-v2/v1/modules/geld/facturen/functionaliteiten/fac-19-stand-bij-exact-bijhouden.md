# FAC-19 De stand bij Exact bijhouden

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per uitgegeven factuur met de hand vastleggen of hij nog niet bij Exact is, overgedragen is of geboekt is, met wie en wanneer. Er is geen koppeling met Exact.
- **Stand in v1:** aan (`facturen.mjs:578-587`). `[gecontroleerd]`.
- **Wie:** `factuur.overdracht` (`facturen.mjs:580`).
- **Schermen:** kaart Exact met een keuzelijst op een uitgegeven factuur (`sales/schermen.js:1974-1977`). Het overzicht toont daarnaast de stand van de automatische verzending naar Exact uit `factuur_exact` (FAC-09).
- **Routes, functie of taak:** `POST /api/facturen/:id/overdracht` (`facturen.mjs:579`).
- **Regels:**
  - Status `niet`, `overgedragen` of `geboekt` (`facturen.mjs:581`, `migraties/011-facturen.sql:45`).
  - Alleen een uitgegeven factuur, anders 409 (`facturen.mjs:582-584`). De trigger staat deze velden ook na uitgifte toe (`migraties/1375-harvest-betaald-portaal.sql:24`).
  - Zet wie en wanneer; `row_version` een omhoog (`facturen.mjs:582`).
  - Audit `factuur.overdracht` (`facturen.mjs:585`).
- **Gegevens:** schrijft `factuur`.
- **Toets:** `toets.mjs:735-737`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/overdracht'` | `facturen.mjs:579` |
