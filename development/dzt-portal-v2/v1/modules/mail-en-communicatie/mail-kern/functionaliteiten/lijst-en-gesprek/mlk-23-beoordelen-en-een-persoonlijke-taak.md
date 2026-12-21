# MLK-23 Beoordelen en een persoonlijke taak

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het beoordelen uit het oorspronkelijke pakket: een gesprek als alleen informatie of geen actie markeren, een persoonlijke taak uit een gesprek maken of aan een bestaande taak hangen, een nieuwe reactie op een gekoppelde taak als gezien markeren en een taak afvinken.
- **Stand in v1:** aan voor `local`; een taak naar Notion of Linear geeft 409 `adapter_not_active` (`mail/domain.mjs:95`). `GET /work-items` en `POST /work-items/:id/done` hebben in de repo geen aanroep buiten `mail/toets.mjs` `[gecontroleerd]` (zoekopdracht).
- **Wie:** schrijven alleen als `editor` (`mail/domain.mjs:27-33`); taken zijn per maker (`mail/domain.mjs:84`, `mail/domain.mjs:174`).
- **Schermen:** Command `#gesprek/<id>`: Alleen informatie, Geen actie, Maak taak, Nieuwe reactie gezien (`app.js:4107-4110`, `app.js:4127-4137`, `app.js:4219-4222`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/classification` (`mail/routes.mjs:762-763`); `POST /api/v1/threads/:id/acknowledge` (`mail/routes.mjs:764-765`); `POST /api/v1/threads/:id/work-items` (`mail/routes.mjs:766-771`); `GET /api/v1/work-items` (`mail/routes.mjs:772`); `POST /api/v1/work-items/:id/done` (`mail/routes.mjs:773`); `createService` (`mail/domain.mjs:54-186`).
- **Regels:** beoordelen kan alleen `information` of `none` (`mail/domain.mjs:143`). Elke schrijfactie vraagt de verwachte inhoudsversie en geeft 409 `thread_changed` bij een andere (`mail/domain.mjs:97`, `mail/domain.mjs:131`, `mail/domain.mjs:147`, `mail/domain.mjs:163`). Titel 3 tot 240 tekens, soort `action`, `decision` of `waiting`, datum JJJJ-MM-DD (`mail/domain.mjs:89-92`). Eén taak per gesprek; een andere taak geeft 409 (`mail/domain.mjs:98-108`, `mail/domain.mjs:133`). Beoordelen zet `reviewed_version` gelijk aan `content_version` (`mail/domain.mjs:105`, `mail/domain.mjs:148`). Afvinken alleen bij `local` en de juiste versie (`mail/domain.mjs:176-178`). Alles idempotent per sleutel met audit (`mail/domain.mjs:96`, `mail/domain.mjs:118`, `mail/domain.mjs:149`).
- **Gegevens:** schrijft `work_items`, `thread_work_links`, `mail_threads`, `outbox`, `operations`, `audit_events`.
- **Toets:** `mail/toets.mjs:236-238`, `mail/toets.mjs:286`, `mail/toets.mjs:379`; geen toets gevonden op `/classification`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `createService` (`review`, `acknowledge`, `convert`, `link`, `listWork`, `setDone`) | `mail/domain.mjs:54` |
| `threadAccess`, `once` | `mail/domain.mjs:27`, `mail/domain.mjs:39` |
