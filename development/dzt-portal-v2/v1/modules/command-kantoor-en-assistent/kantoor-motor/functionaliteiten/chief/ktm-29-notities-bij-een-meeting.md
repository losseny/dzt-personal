# KTM-29 Notities bij een meeting

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat de eigenaar na "notities:" typt, inspreekt of plakt, wordt een privé notitie bij de afspraak die nu loopt, binnen 10 minuten begint of als laatste afliep vandaag. Een tweede keer vult dezelfde notitie aan. Zonder afspraak een losse privé notitie.
- **Stand in v1:** aan als `intern` is aangesloten (`kantoor/routes.mjs:600`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** de knop Notities bij Chief zet "notities: " in het veld (`app.js:7241`; module Vandaag en dag).
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'chef', tekst: 'notities: …'}` (`kantoor/routes.mjs:599-603`); `notities` (`kantoor/routes.mjs:261-277`); `kiesAfspraak` (`kantoor/werkwoord.mjs:220-224`); de afspraken via `GET /api/meeting` en de notitie via `POST /api/notities` en `POST /api/notities/:id/aanvullen` in het proces.
- **Regels:** `NOTITIES` (`kantoor/werkwoord.mjs:217`); hooguit `MAX_NOTITIE` = 20000 tekens (`kantoor/routes.mjs:260`), getoetst vóór de gewone lengte (`kantoor/routes.mjs:599-603`); de gewone lengte is `MAX_VRAAG` = 1000 tekens (`kantoor/kern.mjs:228`, getoetst op `kantoor/routes.mjs:605`). Eén notitie per afspraak via `meetingUuid` (`kantoor/routes.mjs:266-267`). Het bericht en het antwoord zijn privé (`kantoor/routes.mjs:273-274`). Geen model. In het log alleen de id (`kantoor/routes.mjs:275`).
- **Gegevens:** schrijft `kantoor_bericht`; via de routes `notitie`.
- **Toets:** `kantoor/toets-werkwoord.mjs:12`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notities`, `NOTITIES`, `kiesAfspraak`, `MAX_NOTITIE` | `kantoor/routes.mjs:261`, `kantoor/werkwoord.mjs:217`, `kantoor/werkwoord.mjs:220`, `kantoor/routes.mjs:260` |
