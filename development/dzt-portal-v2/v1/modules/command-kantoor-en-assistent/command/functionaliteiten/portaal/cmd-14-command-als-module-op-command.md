# CMD-14 Command als module op `/command`

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het portaal is Command de pagina `/command` met het menu en de appbar van het portaal; daar draait wat nog geen eigen
  portaalmodule heeft (onder meer de werklijst, Instellingen, Mailregels, de klantkaart en de privéschermen).
- **Stand in v1:** aan, alleen voor de eigenaar.
- **Wie:** de eigenaar; het tweede slot na de identiteit laat anderen niet door (`server.mjs:1550`, commentaar `server.mjs:1587`).
- **Schermen:** `/command` op `portal.dztechnologies.dev`.
- **Routes, functie of taak:** `GET /command` geeft `index.html` (`server.mjs:1587`); het eerste slot laat `/command`, `/api/…` en de
  paden van `STATISCH` door (`commandOpPortaal`, `server.mjs:1257-1258`, `server.mjs:1404`). In de pagina: het blok `if (opPortaal)`
  (`app.js:146-160`).
- **Regels:**
  - De titel wordt "DZT Portaal", de merknaam "Portaal", de zoekknop in de kop gaat weg en de pagina krijgt de klasse `cmd-portaal`
    (`app.js:147-155`, opmaak `index.html:1839-1842`).
  - De titel in de appbar volgt de `h1` van het scherm (`app.js:156-159`).
  - Het menu van Command krimpt tot Home en Werklijst ([CMD-02](../opbouw-en-navigatie/cmd-02-het-menu-per-rol.md), `app.js:264`).
  - Geen eigen servicewerker en niets in de opslag van de browser (`app.js:109-110`, `app.js:5135`, `app.js:6466`).
- **Gegevens:** geen.
- **Toets:** `portaal/toets.mjs:39` toetst dat `GET /app.js` en `GET /sw.js` niet in `portaalEigenaarMag` staan; het slot
  `commandOpPortaal` zelf is in de gelezen regels niet getoetst `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels; het tweede slot (`isFitEigenaar`, `portaalLeesMag`) is niet verder gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `commandOpPortaal` | `server.mjs:1257-1258`, `server.mjs:1404` |
| Tweede slot | `server.mjs:1550` |
| `/command` | `server.mjs:1587` |
| Portaalstijl in de pagina | `app.js:146-160` |
