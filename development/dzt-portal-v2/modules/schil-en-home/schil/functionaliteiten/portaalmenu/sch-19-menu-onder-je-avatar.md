# SCH-19 Je avatar rechtsboven met Profiel, Instellingen en Feedback

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** rechtsboven staat de avatar van de gebruiker. Een tik opent een klein menu met Profiel en Instellingen; voor de eigenaar ook Feedback.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** iedereen met een profiel; Feedback alleen wie `command` heeft (`dzt-schil.js:958`).
- **Schermen:** `header.kop` op de telefoon en `.appbar` (of daarin `.ov-rechts`) op de computer, altijd als laatste (`dzt-schil.js:953`, `dzt-schil.js:1285`, `dzt-schil.js:1288`).
- **Routes, functie of taak:** `GET /api/profiel` (`dzt-schil.js:715`; module profiel-en-team). `ikKnop` (`dzt-schil.js:950-963`).
- **Regels:** zonder profiel geen knop (`dzt-schil.js:951`). De links zijn `/#profiel`, `/#instellingen` en `/#feedback`; ze worden bij het openen gezet omdat bij het eerste tekenen nog niet bekend is of de gebruiker de eigenaar is (`dzt-schil.js:955-959`). Een klik buiten het menu sluit het (`dzt-schil.js:961`). Het event `dzt-profiel` vervangt het profiel en tekent de knop opnieuw (`dzt-schil.js:716`).
- **Gegevens:** geen eigen gegevens.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ikKnop` | `dzt-schil.js:950` |
| het ophalen van het profiel | `dzt-schil.js:715-716` |
