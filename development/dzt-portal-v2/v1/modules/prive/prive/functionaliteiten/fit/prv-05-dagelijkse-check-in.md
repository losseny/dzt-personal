# PRV-05 Fit: de dagelijkse check-in

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één check-in per dag met energie en optioneel slaap, gewicht, taille en een korte notitie. Opnieuw opslaan op dezelfde dag
  werkt de rij bij.
- **Stand in v1:** achter de flag `cc.fit` (false, `migraties/502-fit.sql:159`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#fit`, het formulier Check-in (`app.js:9842-9862`).
- **Routes, functie of taak:** `POST /api/fit` met `{ checkin }` (`fit/routes.mjs:49-50`); `checkin` (`fit/opslag.mjs:101-114`),
  `validateCheckin` (`fit/kern.mjs:90-102`).
- **Regels:**
  - Datum binnen het programma en niet na vandaag (`fit/kern.mjs:93`).
  - Energie een geheel getal van 1 tot 10; slaap 0 tot 24; gewicht 20 tot 400; taille 30 tot 250; notitie hooguit 500 tekens
    (`fit/kern.mjs:95-100`); de database heeft dezelfde grenzen (`migraties/502-fit.sql:78-82`).
  - Minstens één veld (`fit/kern.mjs:101`).
  - `expected_version` 0 maakt een nieuwe rij, anders alleen bijwerken met dezelfde versie; anders 409 (`fit/opslag.mjs:106-111`).
  - Het scherm laadt eerst de nieuwe dag als het formulier over middernacht open stond (`app.js:9852`).
- **Gegevens:** schrijft `personal_fit.checkins`.
- **Toets:** `fit/toets.mjs:81`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `validateCheckin` | `fit/kern.mjs:90` |
| `checkin` | `fit/opslag.mjs:101` |
| formulier in `toonFit` | `app.js:9842` |
