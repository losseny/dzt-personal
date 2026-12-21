# CMD-22 Lezen zonder verbinding

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding of met een verlopen aanmelding geeft een `GET` de lokale kopie van precies dat pad, met wat er nog in de
  wachtrij staat eroverheen. Notities komen uit de volledige notitiekopie, ook met zoeken en een filter op project.
- **Stand in v1:** aan op app.
- **Wie:** de ingelogde gebruiker.
- **Schermen:** elk scherm dat `api()` gebruikt.
- **Routes, functie of taak:** `zonderServer` (`app.js:5156-5172`), `uitKopie` (`app.js:5149-5154`), `notitiesLokaal`
  (`app.js:5256-5271`), `kopieTelt` (`app.js:5147-5148`).
- **Regels:**
  - Een kopie telt 14 dagen na de laatste keer dat hij van de server kwam (`HOUDBAAR`, `app.js:5147-5148`); een kopie zonder tijd
    telt ook (`app.js:5148`).
  - Is er geen kopie, of is hij te oud, dan een melding met de reden ("dit is op dit apparaat nog niet eerder geladen" of "ouder dan 14
    dagen") (`app.js:5165-5166`).
  - `uitKopie` (gebruikt door het startscherm en Open om eerst te tekenen) neemt een kopie alleen tot 12 uur oud (`app.js:5141`,
    `app.js:5151`).
  - Bij reden `aanmelden` op `/api/ik` nooit de kopie (`app.js:5161`).
  - Notities tellen 14 dagen na de laatste bijwerking (`app.js:5257-5258`).
- **Gegevens:** IndexedDB `dzt-uren-<id>`: `cache`, `notities`.
- **Toets:** `toets.mjs:2622-2653` (deels: `zonderServer` met de kopie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `HOUDBAAR`, `kopieTelt`, `uitKopie` | `app.js:5147-5154` |
| `zonderServer` | `app.js:5156-5172` |
| `notitiesLokaal` | `app.js:5256-5271` |
