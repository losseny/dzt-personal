# PRV-09 Fit: agenda-waarneming van de gekoppelde trainingen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk half uur leest de server in de agenda van de eigenaar de afspraken die vooraf aan een training zijn gekoppeld en legt
  vast wat hij zag (status, tijd, plek, zichtbaarheid). Die stand toont PRV-03 per training.
- **Stand in v1:** achter de flag `cc.fit` (false, `migraties/502-fit.sql:159`); uit = de taak doet niets (`fit/coach.mjs:129`).
- **Wie:** de taak, voor de eigenaar.
- **Schermen:** geen eigen scherm; de uitkomst staat op `#fit` (`app.js:9867`, `app.js:9892`).
- **Routes, functie of taak:** achtergrondtaak `fit-agenda`, elke `30 * 60_000` ms (`server.mjs:2053-2057`); `fitWaarneming`
  (`fit/coach.mjs:128-144`), `normalizeObservation` (`fit/agenda.mjs:4-17`), `recordCalendarRead` (`fit/agenda.mjs:25-35`),
  `recordObservations` en `recordSyncFailure` (`fit/opslag.mjs:115-135`), `linkedEvents` (`fit/opslag.mjs:137-143`).
- **Regels:**
  - Alleen de vooraf gekoppelde afspraak-id's, nooit op titel (`fit/opslag.mjs:136-143`); alleen de agenda `primary` (`fit/coach.mjs:131`).
  - Venster van gisteren tot 90 dagen vooruit, ook afgezegde afspraken (`fit/coach.mjs:128`, `fit/coach.mjs:133-137`).
  - Een mislukte lezing legt alleen de code `CALENDAR_READ_FAILED` vast en laat de vorige waarnemingen staan (`fit/coach.mjs:138`,
    `fit/agenda.mjs:27`, `fit/opslag.mjs:117-119`); een afspraak die niet terugkomt telt niet als weg (`fit/coach.mjs:125-126`).
  - Een oudere waarneming overschrijft een nieuwere niet (`fit/opslag.mjs:127`); hooguit 500 waarnemingen per lezing (`fit/agenda.mjs:28`).
  - Schrijft nooit in de agenda (`fit/opslag.mjs:133`).
  - Het log alleen bij een mislukte lezing, als code (`server.mjs:2055`).
- **Gegevens:** schrijft `personal_fit.calendar_links` (kolommen `observation`, `observed_at`) en `personal_fit.sync_state`; leest de
  agenda via `leesAgenda` (module Vandaag en dag).
- **Toets:** `fit/toets.mjs:125` (blok van de coach); of de waarneming daar zelf getoetst wordt, is niet nagelezen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('fit-agenda', ...)` | `server.mjs:2053` |
| `fitWaarneming` | `fit/coach.mjs:128` |
| `normalizeObservation`, `mergeObservation`, `recordCalendarRead` | `fit/agenda.mjs:4`, `fit/agenda.mjs:19`, `fit/agenda.mjs:25` |
