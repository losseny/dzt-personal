# HOM-34 De servicewerker van Home: pushmeldingen tonen en de schil bewaren

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De werker van Home toont een pushmelding die op zijn scope binnenkomt, opent bij een tik het pad uit het bericht en bewaart de bestanden van de schil van Home.
- **Stand in v1:** aan zodra de werker is geregistreerd; dat gebeurt alleen met `portaal.offline` (`portaal/portaal.js:41`). `[gecontroleerd]`.
- **Wie:** Wie de werker op zijn toestel heeft.
- **Schermen:** Geen scherm.
- **Routes, functie of taak:** Statisch pad `/portaal-sw.js` (`server.mjs:1195`). Events `push` en `notificationclick` (`portaal/sw.js:9-27`); `dztSchilwerker` uit `/schilwerker.js` (`portaal/sw.js:28-30`).
- **Regels:** Een link in een bericht wordt alleen gevolgd als hij met één `/` begint of naar een subdomein van `dztechnologies.dev` wijst; anders `/` (`portaal/sw.js:13-14`). Zonder titel of regel gebruikt de melding vaste teksten (`portaal/sw.js:15-16`). Een link naar een ander adres opent in een eigen venster; een link op hetzelfde adres gebruikt een open venster als dat er is (`portaal/sw.js:22-26`). De schil heet `dzt-portaal-1` met een vaste lijst van bestanden (`portaal/sw.js:29-30`). Het commentaar zegt dat een overgenomen abonnement vervalt als de browser het omwisselt (`portaal/sw.js:6-8`); er staat geen handler voor `pushsubscriptionchange` in het bestand.
- **Gegevens:** Op het toestel: de cache `dzt-portaal-1`.
- **Toets:** geen toets gevonden voor `portaal/sw.js`.
- **Zekerheid:** `[gecontroleerd]`; `schilwerker.js` hoort bij de module Schil en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `push`, `notificationclick` | `portaal/sw.js:9`, `portaal/sw.js:18` |
| `dztSchilwerker({ schil, pad, zelf, delen })` | `portaal/sw.js:29` |
