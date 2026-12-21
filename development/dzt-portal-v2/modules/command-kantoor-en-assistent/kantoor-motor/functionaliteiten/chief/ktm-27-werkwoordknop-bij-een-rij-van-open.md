# KTM-27 Werkwoordknop bij een rij van Open

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop bij een rij op Open (herinner, naar een collega, laat) zet zonder model een voorstel in het gesprek met Chief; pas Ja voert uit.
- **Stand in v1:** aan als `openRij` is aangesloten (`kantoor/routes.mjs:571`, `server.mjs:604`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** Open en de ballon van Chief (`app.js:6853`, `app.js:7487`; module Vandaag en dag).
- **Routes, functie of taak:** `POST /api/kantoor {rij, actie}` (`kantoor/routes.mjs:566-580`).
- **Regels:** rij hooguit 160 tekens, actie hooguit 40 (`kantoor/routes.mjs:570`). De rij en de actie komen uit de eigen lijst van de server; een onbekende rij geeft 404, een actie die niet bij de rij hoort of niet in `RIJ_ACTIES` staat 400 (`kantoor/routes.mjs:571-574`). Het voorstel draagt de rij (`kantoor/routes.mjs:577-578`), zodat Ja ook mag als het recht van Chief uit staat (`kantoor/routes.mjs:42-43`).
- **Gegevens:** schrijft `kantoor_bericht`.
- **Toets:** `kantoor/toets.mjs:1853`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `actie` in de POST, `RIJ_ACTIES` | `kantoor/routes.mjs:569`, `kantoor/routes.mjs:42` |
