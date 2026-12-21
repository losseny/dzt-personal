# HOM-09 Deze week: deadlines in de komende zeven dagen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Taken en tickets met een deadline na vandaag en binnen zeven dagen, op datum.
- **Stand in v1:** aan (`portaal/portaal.js:441-446`). `[gecontroleerd]`.
- **Wie:** Wie `werk.gebruiken` of `werk.eigen` heeft.
- **Schermen:** Home, alle skins.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/mijnwerk`.
- **Regels:** Bronnen: doenbare taken, tickets op Nu en tickets op Later (`portaal/portaal.js:443`). Hooguit acht regels (`portaal/portaal.js:444`). Zonder regels geen paneel (`portaal/portaal.js:446`).
- **Gegevens:** Leest via `GET /api/mijnwerk`; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `week7`, `weekPan` | `portaal/portaal.js:443`, `portaal/portaal.js:446` |
