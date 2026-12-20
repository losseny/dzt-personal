# SCH-18 Overal dezelfde kop: DZT Portaal, zonder Naar Command

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het portaal heet het merk in de kop van elke schil Portaal en gaat het naar Home. Links met de klasse `naar-command` verdwijnen.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** iedereen op het portaal.
- **Schermen:** de merkkop in de zijbalk, de lade en `header.kop` van elke schil (`dzt-schil.js:941`).
- **Routes, functie of taak:** geen route. `gelijk` (`dzt-schil.js:940-948`), aangeroepen vanuit `kijk` (`dzt-schil.js:1285`).
- **Regels:** een element `.merknaam` krijgt de tekst Portaal (`dzt-schil.js:942-943`); zonder dat element wordt een tekst die met DZT en een woord begint vervangen door DZT Portaal (`dzt-schil.js:944`). Is het merk een link, dan wijst hij naar `/` (`dzt-schil.js:945`). Elk element `.naar-command` wordt verwijderd (`dzt-schil.js:947`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gelijk` | `dzt-schil.js:940` |
