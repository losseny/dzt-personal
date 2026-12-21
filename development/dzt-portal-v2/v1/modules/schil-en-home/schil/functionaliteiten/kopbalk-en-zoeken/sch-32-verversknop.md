# SCH-32 De verversknop in de geïnstalleerde app

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop Verversen haalt een nieuwe versie van de servicewerker op als die er is en laadt de pagina opnieuw.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`); alleen in een geïnstalleerde app (`display-mode: standalone`) op een toestel zonder muis (`dzt-schil.js:1053`). `[gecontroleerd]`.
- **Wie:** iedereen op zo'n toestel.
- **Schermen:** `header.kop` en `.appbar` (of daarin `.ov-rechts`) van elke schil op het portaal (`dzt-schil.js:1285-1288`).
- **Routes, functie of taak:** geen route. `verversKnop` (`dzt-schil.js:1055-1065`).
- **Regels:** de knop wacht ten hoogste 2500 ms op `update()` van de servicewerker en herlaadt dan (`dzt-schil.js:1059-1060`). Zonder verbinding herlaadt hij ook (`dzt-schil.js:1059`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zonderHerlaad`, `verversKnop` | `dzt-schil.js:1053`, `dzt-schil.js:1055` |
