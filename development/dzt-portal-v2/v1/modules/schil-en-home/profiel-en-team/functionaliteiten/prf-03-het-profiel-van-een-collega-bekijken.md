# PRF-03 Het profiel van een collega bekijken

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega opent het profiel van een ander: foto, naam, functie, specialismen, de tekst over hem, telefoon en e-mail. Alleen lezen.
- **Stand in v1:** aan; geen flag (`profiel/routes.mjs:53-58`). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) (`hulp.mjs:13-14`).
- **Schermen:** het portaal, `#profiel/<id>` (`collega`, `portaal/portaal.js:1353-1370`; router `portaal/portaal.js:2778`, `portaal/portaal.js:2785`); bereikbaar vanaf de kaarten op `#team` (`portaal/portaal.js:1453`).
- **Routes, functie of taak:** `GET /api/profiel/:id` (`profiel/routes.mjs:53-58`); `lees` (`profiel/routes.mjs:40-42`).
- **Regels:** Alleen iemand uit de kring is te lezen: de query filtert op `KRING_SQL`; anders 404 (`profiel/routes.mjs:42`, `profiel/routes.mjs:56`). Het antwoord bevat ook `eigen` en `magFotoWeg` (`profiel/routes.mjs:57`). Is het het eigen id, dan gaat het scherm naar `#profiel` (`portaal/portaal.js:1358`). Bij 404 of 403 toont het scherm dat het profiel niet (meer) bestaat (`portaal/portaal.js:1357`). Telefoon en e-mail zijn links (`tel:`, `mailto:`) (`portaal/portaal.js:1367-1368`).
- **Gegevens:** leest `gebruiker`, `profiel`.
- **Toets:** `profiel/toets.mjs:86`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/profiel/:id'`, `lees` | `profiel/routes.mjs:53`, `profiel/routes.mjs:40` |
| `collega` | `portaal/portaal.js:1353` |
