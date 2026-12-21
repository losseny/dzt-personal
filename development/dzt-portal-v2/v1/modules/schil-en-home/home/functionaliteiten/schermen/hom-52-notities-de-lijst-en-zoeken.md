# HOM-52 Notities: de lijst en zoeken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De notities per klant gegroepeerd, nieuwste eerst, met een zoekveld en een knop voor een nieuwe notitie.
- **Stand in v1:** aan (`portaal/portaal.js:2217-2236`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2792`).
- **Schermen:** `/#notities`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/notities` en `GET /api/notities?zoek=` (`portaal/portaal.js:2223`).
- **Regels:** Zoeken wacht 300 ms na de laatste toets (`portaal/portaal.js:2233`). Alleen het antwoord op de laatste zoekvraag wordt getoond (`portaal/portaal.js:2220-2224`). Een notitie zonder klant staat onder Algemeen (`portaal/portaal.js:2226`). Een privénotitie en een ingesproken notitie die nog beoordeeld moet worden krijgen een label (`portaal/portaal.js:2228-2229`).
- **Gegevens:** Leest via de module Notities.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitiesScherm` | `portaal/portaal.js:2217` |
