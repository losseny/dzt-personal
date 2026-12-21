# SVC-13 Ik pak hem op

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** iemand van het team zet een ticket zonder eigenaar op zijn eigen naam. Pakte een collega hem net, dan zegt de server wie en wanneer en gebeurt er niets.
- **Stand in v1:** achter `werk` en `werk.schrijver`. `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`; anders 404 (`werk/routes.mjs:447`).
- **Schermen:** de knop op het ticketdetail en in het blok Nog niet opgepakt (`werk/scherm.js:1388-1395`, `werk/scherm.js:1039`, `werk/scherm.js:1464`).
- **Routes, functie of taak:** `POST /api/werk/:id/oppakken` (`werk/routes.mjs:445-454`).
- **Regels:** het item wordt vergrendeld (`werk/routes.mjs:446`). Staat er al iemand op, dan 409 met de voornaam en het tijdstip van oppakken (`werk/routes.mjs:448-451`). Een gesloten ticket geeft 400 (`werk/routes.mjs:452`). Triage wordt Te doen; het schrijven gaat via `wijzig()` (`werk/routes.mjs:453`). De knop staat alleen bij een open ticket zonder eigenaar dat niet in de stagepool staat (`werk/scherm.js:1389`). Het tijdstip van oppakken zet een trigger (`migraties/1390-support-escalatie.sql:26-31`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`.
- **Toets:** `werk/toets-escalatie.mjs` (twee tegelijk = één winnaar en één 409).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/oppakken'` | `werk/routes.mjs:445` |
| `oppakKnop` | `werk/scherm.js:1388` |
| trigger `werkitem_opgepakt` | `migraties/1390-support-escalatie.sql:27` |
