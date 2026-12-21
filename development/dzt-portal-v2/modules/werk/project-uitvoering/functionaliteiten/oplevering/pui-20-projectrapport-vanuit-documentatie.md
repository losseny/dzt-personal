# PUI-20 Het projectrapport vanuit Documentatie

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de knop Rapport (PDF) in Documentatie geeft bij een project met de oplevering aan het opleverrapport; anders, of voor een partner of met een sectie, het installatierapport.
- **Stand in v1:** achter de flag `werk` (false) (`oplevering/oplevering.mjs:323`). De route staat in deze module; het installatierapport zelf is beschreven bij Project-documenten (PDO-40). `[gecontroleerd]`.
- **Wie:** het team, of een partner van het project (`oplevering/oplevering.mjs:322-323`).
- **Schermen:** knoppen in Documentatie (`werk/scherm.js:2382`, `werk/scherm.js:2388`, `werk/scherm.js:2440`).
- **Routes, functie of taak:** `GET /api/projectdocrapport/:id` en `?sectie=` (`oplevering/oplevering.mjs:321-331`).
- **Regels:**
  - Team, geen sectie en de oplevering aan: het opleverrapport zoals PUI-19 (`oplevering/oplevering.mjs:325-326`).
  - Anders het installatierapport van nu, of één sectie, nooit bewaard (`oplevering/oplevering.mjs:327-330`, commentaar `oplevering/oplevering.mjs:317-320`).
  - De bestandsnaam is `installatierapport-…` of `documentatie-<sectie>-…` (`oplevering/oplevering.mjs:330`).
- **Gegevens:** leest `oplevering`, `project`, `klant` en de documentatie.
- **Toets:** `oplevering/toets.mjs:129`, `oplevering/toets.mjs:336`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectdocrapport/:id'` | `oplevering/oplevering.mjs:321` |
