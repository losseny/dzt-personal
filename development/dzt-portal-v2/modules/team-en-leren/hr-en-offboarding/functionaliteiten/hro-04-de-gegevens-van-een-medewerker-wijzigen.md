# HRO-04 De gegevens van een medewerker wijzigen

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar past naam, functie, e-mail, soort, start, eind, in dienst, notitie, contracturen per week en verlofrecht per jaar aan, of koppelt een account.
- **Stand in v1:** aan (`hr/routes.mjs:87-102`).
- **Wie:** alleen de eigenaar.
- **Schermen:** portaal `/#hr/<id>`, knop Gegevens met een venster (`bewerkMw`, `portaal/portaal.js:2660-2678`).
- **Routes, functie of taak:** `PUT /api/hr/:id` (`hr/routes.mjs:87`).
- **Regels:**
  - Dezelfde keuring als bij maken, met `row_version` verplicht (`hr/kern.mjs:47`).
  - De rij wordt vastgezet (`FOR UPDATE`); een andere `row_version` geeft 409 "deze map is intussen gewijzigd" (`hr/routes.mjs:90-93`).
  - Een nieuw account moet bestaan en vrij zijn (`hr/routes.mjs:94`); eind niet voor start, ook tegen de bestaande waarden (`hr/routes.mjs:95-96`).
  - Contracturen in minuten per week, 60 tot 3600; verlofrecht in minuten per jaar, 0 tot 200000; leeg is toegestaan (`hr/kern.mjs:43-45`; database `migraties/1550-verlof.sql:11-13`). Het scherm vraagt uren en rekent om naar minuten (`portaal/portaal.js:2667-2669`).
  - `row_version` gaat één omhoog (`hr/routes.mjs:98`).
  - Audit `hr.map.wijzig` met alleen de namen van de gewijzigde velden (`hr/routes.mjs:100`).
  - Een medewerker weghalen bestaat niet: de app mag niet DELETE op `hr_medewerker`; uit dienst is `actief = false` (`migraties/1323-hr.sql:49`).
- **Gegevens:** schrijft `hr_medewerker`; leest `gebruiker`.
- **Toets:** `hr/toets.mjs:152-154`; `verlof/toets.mjs:144-147` (contracturen en verlofrecht via deze route, een andere admin 404).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/hr/:id'`, `bewerkMw` | `hr/routes.mjs:87`, `portaal/portaal.js:2660` |
