# HOM-66 Grafieken en de kleine lijn op een tegel

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het scherm tekent zelf een kleine lijn van een reeks op een tegel en een grafiek als lijn of als staven, zonder bibliotheek.
- **Stand in v1:** aan (`portaal/portaal.js:2436-2458`). `[gecontroleerd]`.
- **Wie:** Wie een sectie opent.
- **Schermen:** `/#sectie/<naam>`.
- **Routes, functie of taak:** Geen route; `sparkline` en `sectieGrafiek` (`portaal/portaal.js:2437`, `portaal/portaal.js:2443`).
- **Regels:** De kleine lijn wordt niet getekend bij een lege reeks of een reeks van alleen nullen (`portaal/portaal.js:2438`). De schaal van een grafiek is het hoogste getal van alle reeksen, met een minimum van 1 (`portaal/portaal.js:2444`). Een getal van 10000 of meer op de as wordt in duizendtallen geschreven (`portaal/portaal.js:2446`). Een grafiek met de soort `lijn` wordt een lijn, elke andere soort staven (`portaal/portaal.js:2451-2452`). De grafiek heeft een tekst voor schermlezers met alle waarden (`portaal/portaal.js:2457`). Een legenda staat er alleen bij meer dan één reeks (`portaal/portaal.js:2456`).
- **Gegevens:** Geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `svg`, `sparkline`, `sectieGrafiek` | `portaal/portaal.js:2436`, `portaal/portaal.js:2437`, `portaal/portaal.js:2443` |
