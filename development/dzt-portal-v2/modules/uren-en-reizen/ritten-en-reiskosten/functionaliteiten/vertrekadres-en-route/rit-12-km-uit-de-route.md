# RIT-12 Km uit de route

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het portaal stelt de km van een rit voor: één lus van het vertrekpunt naar de bestemming en terug, in hectometers, met heen en terug apart en de reistijd zonder verkeer. Het is een voorstel; de rit bewaart wat de medewerker opslaat.
- **Stand in v1:** aan; geen flag. Zonder sleutel voor de routedienst geeft de route 503 "routeberekening is nog niet ingericht" (`vertrekadres.mjs:100`). Of de sleutel in productie staat is `[onbekend]`.
- **Wie:** `rit.eigen` (`vertrekadres.mjs:75`).
- **Schermen:** Command, het ritvenster (`app.js:1778-1788`); Ritten nalopen (`ritten/schermen.js:37`, `ritten/schermen.js:60-66`); de Uren-app bij een stuk, Klaar en voorstellen (`urenapp/urenapp.js:374`, `urenapp/urenapp.js:945`, `urenapp/urenapp.js:1039`, `urenapp/urenapp.js:1275`; module Uren).
- **Routes, functie of taak:** `GET /api/ritafstand?bestemming=&van=&terug=&vanaf=kantoor` (`vertrekadres.mjs:74`); de routevraag `echteRoute` (RIT-13).
- **Regels:**
  - `vanaf=kantoor`: begin en eind zijn het bedrijfsadres uit de instelling `bedrijf`; zonder dat adres 409 (`vertrekadres.mjs:77-82`).
  - De bestemming heeft 4 tot en met 200 tekens (`vertrekadres.mjs:83`). Is de bestemming de naam van een `plek`, dan gaat het adres van die plek naar de routedienst (`vertrekadres.mjs:84-85`).
  - `van` en `terug` zijn optioneel, elk 4 tot en met 200 tekens; leeg is het eigen vertrekadres. Zonder beide eigen punten en zonder vertrekadres: 409 (`vertrekadres.mjs:86-88`).
  - Het eigen adres en het kantooradres staan nooit in het antwoord (`vertrekadres.mjs:72`, `vertrekadres.mjs:77`).
  - Per been een cache op gebruiker, begin en eind (zonder hoofdletters); boven 2000 sleutels wordt de cache leeggemaakt (`vertrekadres.mjs:91-93`, `vertrekadres.mjs:102`).
  - Hooguit 50 routevragen per gebruiker per dag in Nederlandse tijd, anders 429 (`vertrekadres.mjs:18`, `vertrekadres.mjs:94-96`). Een storing telt niet mee, "geen route" wel (`vertrekadres.mjs:98-99`).
  - Storing: 503; geen route of 0 meter: 404 met de naam van het veld dat faalt, nooit het adres (`vertrekadres.mjs:90`, `vertrekadres.mjs:100-101`, `vertrekadres.mjs:107`, `vertrekadres.mjs:109`).
  - Terug is gelijk aan heen als het eindpunt gelijk is aan het beginpunt; anders een tweede routevraag (`vertrekadres.mjs:108-109`).
  - `km_hm` = heen plus terug in meters gedeeld door 100, afgerond, minimaal 1; `terug_hm` = `km_hm` min `heen_hm` (`vertrekadres.mjs:110-111`, `vertrekadres.mjs:115`).
  - Boven 20000 hm (2000 km): 422 (`vertrekadres.mjs:112-113`).
  - `heen_min` en `terug_min` (zonder verkeer) alleen als beide bekend zijn (`vertrekadres.mjs:114-115`).
  - Cache en teller staan in het geheugen van het proces (`vertrekadres.mjs:48`).
- **Gegevens:** leest `gebruiker_vertrekadres`, `instelling` (`bedrijf`), `plek`; extern `routes.googleapis.com`.
- **Toets:** `toets.mjs:1955-1987` (met een nep-route: zonder adres 409, van en terug, twee eigen punten zonder vertrekadres); `urenapp/toets.mjs:188`, `urenapp/toets.mjs:216-218` (vanaf kantoor).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ritafstand'`, `meters`, `MAX_ROUTES_PER_DAG`, de kantoorregel, de plekregel | `vertrekadres.mjs:74`, `vertrekadres.mjs:91`, `vertrekadres.mjs:18`, `vertrekadres.mjs:78`, `vertrekadres.mjs:85` |
