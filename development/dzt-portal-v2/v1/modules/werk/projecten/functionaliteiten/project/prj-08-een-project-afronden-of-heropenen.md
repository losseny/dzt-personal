# PRJ-08 Een project afronden of heropenen

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een project op afgerond zetten (met de datum van vandaag) of weer openen. `actief` (uren boeken) blijft wat het is.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken`. Het commentaar zegt dat het besluit de leider noemt maar de code dat niet toetst (`werk/projecten.mjs:580`).
- **Schermen:** Werk, projectpagina, blad van de standchip met de keuze Afgerond; daarna een melding met Ongedaan (`werk/scherm.js:2068`, `werk/scherm.js:2073-2084`). Heropenen gaat eerst, daarna de andere velden (`werk/scherm.js:2073-2076`).
- **Routes, functie of taak:** `POST /api/werkprojecten/:id/afronden` (`werk/projecten.mjs:581-589`).
- **Regels:** `af` moet een boolean zijn (`werk/projecten.mjs:583`); `row_version` moet kloppen (`werk/projecten.mjs:584`); al afgerond of niet afgerond geeft 409 (`werk/projecten.mjs:585`). Audit `project.afgerond` of `project.heropend` (`werk/projecten.mjs:587`). Op een afgerond project weigeren de andere schrijfroutes van deze module met 409 (bijvoorbeeld `werk/projecten.mjs:499`, `werk/projecten.mjs:820`, `werk/projecten.mjs:844`).
- **Gegevens:** schrijft `project.afgerond_op`, `audit_event`.
- **Toets:** `werk/toets.mjs:443` (blok projecten P2: afronden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkprojecten/:id/afronden'` | `werk/projecten.mjs:581` |
| `projectBlad` (stand) | `werk/scherm.js:2055-2084` |
