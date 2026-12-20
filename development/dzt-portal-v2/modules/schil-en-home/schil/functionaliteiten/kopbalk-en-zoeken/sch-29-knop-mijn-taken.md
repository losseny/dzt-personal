# SCH-29 De knop Mijn taken in de kopbalk

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een icoon in de kopbalk opent de takenlijst op `/tekst`.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** wie het recht `werk.gebruiken` heeft en niet de rol finance, partner, marketing, klant, stagiair of agent (`dzt-schil.js:986`).
- **Schermen:** `header.kop` en `.appbar` (of daarin `.ov-rechts`) van elke schil op het portaal (`dzt-schil.js:1285-1288`).
- **Routes, functie of taak:** geen route; een link naar `/tekst` (module van de takenlijst, `vandaag/`). `dashKnop` (`dzt-schil.js:1009-1016`).
- **Regels:** zonder recht wordt de knop verwijderd (`dzt-schil.js:1012`). De klasse en de variabelen heten nog `portaal-dash` en `DASH`; het doel is sinds de wijziging in het commentaar de takenlijst, niet `/dashboard` (`dzt-schil.js:1007-1008`, `dzt-schil.js:1013`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden voor de knop.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `magDash`, `dashKnop` | `dzt-schil.js:986`, `dzt-schil.js:1009` |
