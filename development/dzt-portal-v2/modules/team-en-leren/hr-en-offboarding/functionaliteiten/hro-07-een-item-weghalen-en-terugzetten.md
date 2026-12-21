# HRO-07 Een item weghalen en terugzetten

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar haalt een item weg en kan het terugzetten. Weghalen is een markering; het item blijft bestaan.
- **Stand in v1:** aan (`hr/routes.mjs:133`, `hr/routes.mjs:137`).
- **Wie:** alleen de eigenaar; Claude via `hr_schrijven` met `weg` (HRO-11).
- **Schermen:** portaal `/#hr/<id>`: Weghalen met een bevestiging (`portaal/portaal.js:2726`), daarna een melding met Ongedaan (`portaal/portaal.js:2707-2711`); bij "Toon weggehaald" een knop Terugzetten (`portaal/portaal.js:2723`, `portaal/portaal.js:2750-2751`).
- **Routes, functie of taak:** `PUT /api/hritem/:id` met `weg: true` of `weg: false` (`hr/routes.mjs:123`).
- **Regels:**
  - `weg` alleen bij een wijziging en alleen ja of nee (`hr/kern.mjs:92`).
  - `weg: true` zet het tijdstip, of houdt het oude als het al weg was; `weg: false` maakt het leeg (`hr/routes.mjs:133`).
  - Audit `hr.item.weg` of `hr.item.terug` (`hr/routes.mjs:137`).
  - De app mag niet DELETE op `hr_item` (`migraties/1323-hr.sql:24`, `migraties/1323-hr.sql:49`).
  - De melding met Ongedaan staat 10000 ms (`portaal/portaal.js:2708`).
  - Weggehaalde plus- en minpunten tellen niet in de cijfers (`hr/cijfers.mjs:50`).
- **Gegevens:** schrijft `hr_item.weg`.
- **Toets:** `hr/toets.mjs:80` (geen DELETE), `hr/toets.mjs:126-130`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `weg` in `'PUT /api/hritem/:id'`, `zet` | `hr/routes.mjs:133`, `portaal/portaal.js:2705` |
