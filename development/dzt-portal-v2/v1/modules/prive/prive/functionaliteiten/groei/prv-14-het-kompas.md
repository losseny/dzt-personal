# PRV-14 Groei: het kompas

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee velden bovenaan de route: wie de eigenaar wil zijn ("ik ben") en waarom. Eén kompas per eigenaar.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`: de kaart Kompas (`app.js:9762`) en het venster Je kompas (`grKompasVenster`, `app.js:9387-9400`);
  Formuleer met de coach kan het kompas ook zetten (`app.js:9651`, PRV-19).
- **Routes, functie of taak:** `POST /api/groei` met `{ kompas }` (`groei/routes.mjs:137-144`).
- **Regels:** `ik_ben` hooguit 300 tekens en `waarom` hooguit 1000 (`groei/routes.mjs:139`); `row_version` verplicht, verouderd = 409
  (`groei/routes.mjs:138`, `groei/routes.mjs:142`).
- **Gegevens:** schrijft `personal_groei.roadmap`.
- **Toets:** `groei/toets.mjs:181`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'kompas'` | `groei/routes.mjs:137` |
| `grKompasVenster` | `app.js:9387` |
