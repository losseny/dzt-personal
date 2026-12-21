# HOM-65 De sectie Team: het leerplan van vandaag

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén tegel met getal: het aantal open stukken op het eigen leerplan van vandaag. Geen grafiek.
- **Stand in v1:** aan (`sectie/sectie.mjs:175-179`). `[gecontroleerd]`.
- **Wie:** Wie `GET /api/learning?kort=1` mag lezen.
- **Schermen:** `/#sectie/team`.
- **Routes, functie of taak:** `GET /api/sectie?naam=team`; leest intern `GET /api/learning` met `kort=1` (`sectie/sectie.mjs:176`).
- **Regels:** Zonder dagplan is de tegel zonder getal (`sectie/sectie.mjs:177-178`). De andere onderdelen van de groep Team krijgen van de route geen getal (`sectie/sectie.mjs:178`).
- **Gegevens:** Leest via de module Learning; schrijft niets.
- **Toets:** geen eigen blok gevonden in `sectie/toets.mjs` (koppen gelezen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `team()` | `sectie/sectie.mjs:175` |
