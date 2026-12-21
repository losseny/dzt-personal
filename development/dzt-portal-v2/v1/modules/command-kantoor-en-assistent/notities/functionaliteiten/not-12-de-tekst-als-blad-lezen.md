# NOT-12 De tekst als blad lezen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Command toont de notitie de tekst als blad: korte regels boven een lijstje worden een kopje, regels met "- " een lijstje. Een tik op het blad opent het tekstvak op die plek.
- **Stand in v1:** aan in Command (`app.js:2065-2078`, `app.js:2163-2167`). Het portaal heeft een gewoon tekstvak (`portaal/portaal.js:2214`).
- **Wie:** wie de notitie ziet.
- **Schermen:** Command `#notitie/<id>` (`app.js:2163-2167`).
- **Routes, functie of taak:** geen route; `notitieBlad` (`app.js:2065-2078`).
- **Regels:** een kopje is een regel van hooguit 60 tekens zonder leesteken aan het eind, boven een lijstje of na een witregel met hooguit zes woorden (`app.js:2074`). Alleen weergave; de tekst blijft zoals hij is (`app.js:2062-2063`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieBlad`, `lees`, `schrijf` | `app.js:2065`, `app.js:2164`, `app.js:2165` |
