# Kantoor-motor: offline en toestellen

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Kopie van de GET-antwoorden.** Command bewaart elk GET-antwoord in de lokale opslag, behalve de paden in `NIET_LOKAAL` en `/api/notities` en niet op het portaal (`app.js:5135-5138`). Voor deze module staan in `NIET_LOKAAL` alleen `/api/kantoor?alleen=schrijft` en `/api/vraag` (`app.js:6519`, `app.js:5092`). `GET /api/kantoor` (met bureaus, gesprekken en mailonderwerpen) en `GET /api/kantoor?gesprek=chef` worden dus op het toestel bewaard; het commentaar zegt dat het gesprek offline te lezen blijft (`app.js:6517-6518`). `[gecontroleerd]`
- **Wachtrij.** `POST /api/kantoor` en `POST /api/boardtips` staan niet in `WACHTBAAR`; zonder verbinding geeft Command "dit kan alleen met verbinding" (`app.js:5096`, `app.js:5170`). `[gecontroleerd]`
- **Weergave.** De gekozen weergave van het Kantoor staat in `localStorage` (`kantoor-weergave`, `app.js:10341`, `app.js:10594`).
- **Stem.** De wav komt van de server en wordt als blob gespeeld; valt de server weg, dan een stem van het toestel (`app.js:10243-10273`).
- **Push.** De motor kan pushen naar de eigen toestellen (`push_toestel`), maar krijgt `push: null` van de server (`kantoor/motor.mjs:1171-1181`, `server.mjs:1814-1816`).
