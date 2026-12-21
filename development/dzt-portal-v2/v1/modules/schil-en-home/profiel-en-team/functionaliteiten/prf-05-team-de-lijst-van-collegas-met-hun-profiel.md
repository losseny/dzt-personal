# PRF-05 Team: de lijst van collega's met hun profiel

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een pagina met een kaart per collega: foto of initialen, naam, functie en specialismen. Een tik opent het profiel.
- **Stand in v1:** aan; geen flag in de route (`profiel/routes.mjs:59-64`). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) (`hulp.mjs:13-14`). Het menu toont Team voor elke rol behalve `finance`, `partner`, `marketing` en `klant` (`dzt-schil.js:661`, `dzt-schil.js:684`).
- **Schermen:** het portaal, `#team` (`team`, `portaal/portaal.js:1411-1464`; router `portaal/portaal.js:2786`); menu, groep Team (`dzt-schil.js:684`).
- **Routes, functie of taak:** `GET /api/profielen` (`profiel/routes.mjs:59-64`).
- **Regels:** De lijst bevat iedereen uit de kring op naam, met id, naam, functie, specialismen en het stempel van de foto; geen telefoon en geen e-mail (`profiel/routes.mjs:61-62`). De eigen kaart linkt naar `#profiel`, de andere naar `#profiel/<id>` (`portaal/portaal.js:1453`). Staat het teambord aan voor de kijker (`ik.teambord`), dan haalt dezelfde pagina ook `/api/teambord` op, toont dat onder elk profiel en ververst het elke 30 seconden (`portaal/portaal.js:1413`, `portaal/portaal.js:1458-1463`); dat deel hoort bij de module chat-en-teambord. In die kaart staat ook de eigen stand van PRF-20 (`portaal/portaal.js:1447`). Dezelfde route levert de foto's voor Wie is waar (`portaal/portaal.js:1473`), voor het scherm van Werk (`werk/scherm.js:1728`, `werk/scherm.js:5028`) en voor het zoekvenster van de schil (`dzt-schil.js:1263`).
- **Gegevens:** leest `gebruiker`, `profiel`.
- **Toets:** `profiel/toets.mjs:86`.
- **Zekerheid:** `[gecontroleerd]`; het teambord-deel van de pagina is alleen op de genoemde regels gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/profielen'` | `profiel/routes.mjs:59` |
| `team` | `portaal/portaal.js:1411` |
| menuregel Team en de voorwaarde `team` | `dzt-schil.js:684`, `dzt-schil.js:661` |
