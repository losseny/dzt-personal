# SCH-13 De secties voor de Home per sectie (`dztSecties`)

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een functie die per groep de modules teruggeeft die de gebruiker mag, met hun icoon. De Home per sectie van de module home tekent daarmee zijn tegels.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** dezelfde voorwaarden als het menu (SCH-11).
- **Schermen:** geen eigen scherm; `portaal/portaal.js` roept het aan (module home).
- **Routes, functie of taak:** geen route. `window.dztSecties()` (`dzt-schil.js:693-694`).
- **Regels:** wacht op `/api/ik` (`dzt-schil.js:693`). Geeft een object per groep met `naam` en `items` (`href`, `naam`, `icoon`); modules zonder groep doen niet mee (`dzt-schil.js:694`). Het icoon komt uit `MENU_ICOON` (`dzt-schil.js:842-860`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden in de toetsbestanden op `dztSecties`; `sectie/toets.mjs` is niet gelezen (module home).
- **Zekerheid:** `[gecontroleerd]` voor de functie; het gebruik in `portaal/portaal.js` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztSecties` | `dzt-schil.js:693` |
