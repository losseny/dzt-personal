# CMD-20 Snelle start en wie er kijkt

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het openen registreert Command de servicewerker, vraagt wie er kijkt (`GET /api/ik`), laadt de lijsten
  (`GET /api/lijsten`) en tekent het scherm. In de beginscherm-app tekent hij eerst uit de lokale kopie en kijkt pas daarna bij de server.
- **Stand in v1:** aan.
- **Wie:** iedereen.
- **Schermen:** het scherm van het adres; bij een fout de kaart "Geen toegang" (`app.js:6498`).
- **Routes, functie of taak:** de start (`app.js:6463-6500`); `GET /api/ik`, `GET /api/lijsten` (`server.mjs`, module server).
- **Regels:**
  - De servicewerker alleen buiten het portaal (`app.js:6466`); de browser wordt gevraagd de opslag te bewaren (`app.js:6467`).
  - Alleen in de beginscherm-app (`eigenToestel`, `app.js:108`) eerst uit de kopie en alleen als beide kopieën nog tellen
    (`app.js:6471-6473`). Tot `/api/ik` antwoordt, gaat wat binnenkomt niet in de database van de vorige gebruiker (`nogNietZeker`,
    `app.js:5133`, `app.js:5137`, `app.js:6483-6484`).
  - Meldt de server een ander account dan de kopie, dan laadt de pagina opnieuw (`app.js:6475`).
  - Daarna eventueel door naar het portaal ([CMD-13](../portaal/cmd-13-van-app-naar-het-portaal-bij-de-start.md), `app.js:6478`).
  - Met verbinding gaat weg wat langer dan 14 dagen niet ververst is (`app.js:6480`).
  - Herstelkopieën van mail van een andere gebruiker gaan weg (`app.js:6486`).
  - Daarna: wachtrij tellen, synchroniseren en het scherm-kanaal openen (`app.js:6490-6492`).
  - Een 401 of Access-omleiding bij de start gaat naar `/?aanmelden=1`, één keer (geen lus) (`app.js:6497`).
- **Gegevens:** IndexedDB `dzt-uren-<id>` (cache), `localStorage` met `dzt-mail-herstel:`-sleutels.
- **Toets:** `toets.mjs:2652` (start: niet aangemeld is de inlogpagina).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `eigenToestel` | `app.js:108` |
| De start | `app.js:6463-6500` |
