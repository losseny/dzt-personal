# RGL-26 Plan dit: het concept in Gmail

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klik Zet concept klaar zet het systeem de concepttekst van Plan dit als concept in Gmail: als antwoord in het mailgesprek van de keten, of als nieuwe mail aan een adres dat de eigenaar zelf typt. Nooit versturen; in de agenda gebeurt niets.
- **Stand in v1:** aan; vraagt dat DZT Mail is aangesloten, anders 503 (`ketens/routes.mjs:147`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`ketens/routes.mjs:130`).
- **Schermen:** het vak Plan dit, knop Zet concept klaar (`app.js:8489-8496`).
- **Routes, functie of taak:** `POST /api/ketens` met `{ planConcept }` (`ketens/routes.mjs:145-162`); `zetConcept` uit `kantoor/motor.mjs` (`ketens/routes.mjs:13`, module Kantoor-motor).
- **Regels:**
  - Het voorstel wordt op de server opnieuw berekend (`ketens/routes.mjs:148-149`). Zonder mensen of concept: 409 (`ketens/routes.mjs:150`).
  - De momenten in het verzoek moeten gelijk zijn aan de berekende, anders 409 (`ketens/routes.mjs:152`).
  - Zonder mailgesprek moet `aan` een geldig adres zijn, anders 400 (`ketens/routes.mjs:153-154`).
  - Een vaste sleutel per inhoud: opnieuw klikken geeft geen tweede concept (`ketens/routes.mjs:156-157`).
  - Een fout bij Gmail: 502 (`ketens/routes.mjs:159`). Audit `keten.plan_concept` met stap, wie, het aantal momenten en of er een gesprek was (`ketens/routes.mjs:160`).
- **Gegevens:** `audit_event`; het concept via `zetConcept` (niet gelezen in deze module).
- **Toets:** `ketens/toets.mjs:468` (de concepttekst); de route met `planConcept` niet als eigen blok gevonden `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het deel `planConcept` | `ketens/routes.mjs:145` |
