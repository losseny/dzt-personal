# HRO-09 Plus- en minpunten

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** twee mappen, Pluspunten en Minpunten, voor het eigen oordeel van de eigenaar, met een optionele categorie. Ze tellen mee in de stand en de cijfers (HRO-10).
- **Stand in v1:** aan (`migraties/1333-hr-plus-min.sql:6-9`).
- **Wie:** alleen de eigenaar; Claude via `hr_schrijven` (HRO-11).
- **Schermen:** portaal `/#hr/<id>`, de tabbladen Pluspunten en Minpunten (gemaakt uit `HR_MAP`, `portaal/portaal.js:2523`, op `portaal/portaal.js:2729`) en het veld Categorie in het venster (`portaal/portaal.js:2686`, `portaal/portaal.js:2692`).
- **Routes, functie of taak:** `POST /api/hr/:id/item` en `PUT /api/hritem/:id` met `map` `plus` of `min`.
- **Regels:**
  - Categorie is `afspraken`, `kwaliteit`, `initiatief`, `houding` of `communicatie` (`hr/kern.mjs:12`, `hr/kern.mjs:84`).
  - Een categorie alleen bij plus of min, in de route en in de database (`hr/routes.mjs:34`, `migraties/1333-hr-plus-min.sql:9`); het scherm stuurt bij een andere map geen categorie (`portaal/portaal.js:2696`).
  - Zonder status staat een punt op `klaar` (`hr/routes.mjs:113`, `hr/routes.mjs:116`); het venster kiest ook `klaar` (`portaal/portaal.js:2685`).
  - De knoppen van plus en min tonen geen aantal open (`portaal/portaal.js:2731`).
  - Een punt telt op zijn datum, of zonder datum op de dag van maken (`hr/cijfers.mjs:49`).
- **Gegevens:** `hr_item.map`, `hr_item.categorie`.
- **Toets:** `hr/toets.mjs:23-24`, `hr/toets.mjs:79`, `hr/toets.mjs:133-138`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `PUNTMAPPEN`, `CATEGORIEEN`, `categorieBijMap`, `HR_CAT` | `hr/kern.mjs:11`, `hr/kern.mjs:12`, `hr/routes.mjs:34`, `portaal/portaal.js:2525` |
