# PRV-03 Fit: plan en weekstand bekijken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm Fit 2027 toont het programma, de stand van de week (kracht of PT en reisroutines apart), het gemiddelde van de
  energie, de volgende training, de lijst van trainingen met de stand in de agenda en wanneer de agenda voor het laatst is gelezen.
  De server rekent, het scherm toont.
- **Stand in v1:** achter de flag `cc.fit` (beginwaarde false, `migraties/502-fit.sql:159`); uit = 404 (`fit/routes.mjs:23`).
- **Wie:** de eigenaar (PRV-01).
- **Schermen:** Command `#fit`, `toonFit` (`app.js:9815-9894`); `/api/fit` wordt ook gelezen voor het moment Gym op Je dag
  (`app.js:6978-6979`, module Vandaag en dag).
- **Routes, functie of taak:** `GET /api/fit` (`fit/routes.mjs:35-38`) met `opslag.read` (`fit/opslag.mjs:65-78`) en `projectFitness`
  (`fit/kern.mjs:124-156`).
- **Regels:**
  - Lezen in een eigen alleen-lezen-transactie met de context `fit.owner_id` (`fit/opslag.mjs:19`, `fit/opslag.mjs:25`).
  - Meer dan 200 trainingen geeft 503 `SESSION_LIMIT`, meer dan 500 agendakoppelingen 503 `LINK_LIMIT`; hooguit 100 check-ins
    (`fit/opslag.mjs:68-72`).
  - De weekstand telt alleen trainingen die de eigenaar zelf als gedaan afvinkte (`fit/kern.mjs:127-128`).
  - Het gemiddelde van de energie gaat over de laatste zeven check-ins met energie tot en met vandaag (`fit/kern.mjs:146`, `fit/kern.mjs:150`).
  - Een agendawaarneming ouder dan 48 uur maakt de stand `stale` (`fit/kern.mjs:105`, `fit/kern.mjs:117-118`).
  - De volgende training is de eerste niet gemelde, niet afgezegde vanaf vandaag (`fit/kern.mjs:140-144`).
  - Zonder ingelezen plan: 404 `PROGRAM_NOT_IMPORTED` (`fit/opslag.mjs:37`); het scherm zegt dat er nog geen plan is (`app.js:9819`).
  - Fouten gaan als code naar buiten, nooit als databasemelding (`fit/routes.mjs:25-33`).
  - De naam van de vervanger op het scherm komt uit het plan, niet uit de code (`fit/kern.mjs:152-154`).
- **Gegevens:** leest `personal_fit.programs`, `sessions`, `calendar_links`, `checkins`, `sync_state`.
- **Toets:** `fit/toets.mjs:55`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/fit'` | `fit/routes.mjs:35` |
| `projectFitness`, `calendarState` | `fit/kern.mjs:124`, `fit/kern.mjs:105` |
| `read` | `fit/opslag.mjs:65` |
| `toonFit` | `app.js:9815` |
