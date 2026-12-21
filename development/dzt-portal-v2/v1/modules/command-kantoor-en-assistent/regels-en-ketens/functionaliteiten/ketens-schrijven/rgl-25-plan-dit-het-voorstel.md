# RGL-25 Plan dit: het voorstel

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een stap van soort plannen stelt het systeem voor wie er gaan, hoe lang, de eerste drie vrije momenten in de agenda's van die mensen in de komende twee weken en een concepttekst voor de klant. Er gebeurt nog niets.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de eigenaar (`ketens/routes.mjs:125`).
- **Schermen:** Ketens, knop Plan dit (`app.js:8515`); Vandaag, actie `plan` (`app.js:7976`); het vak `ketenPlan` met keuze van mensen, duur en bevestiging voor wie geen gekoppelde agenda heeft (`app.js:8463-8499`).
- **Routes, functie of taak:** `GET /api/ketenplan?keten&stap&wie&duur&bevestigd` (`ketens/routes.mjs:124-127`); `voorstel` (`ketens/routes.mjs:71-79`); `planVoorstel` (`ketens/plan.mjs:58-79`); `vrijeMomenten` uit `agenda.mjs` (`ketens/plan.mjs:7`, module Vandaag en dag).
- **Regels:**
  - Keten en stap: 32 hex, anders 400; niet te lezen: 502; niet gevonden of niet zakelijk: 404 (`ketens/routes.mjs:72-77`, `ketens/plan.mjs:59-61`).
  - Het team: actieve gebruikers met een voornaam uit `PLAN_TEAM` (`ketens/plan.mjs:10`, `ketens/plan.mjs:14-15`, namen niet overgenomen).
  - Zonder keuze: wie in de namen of de volgende actie van keten en stap genoemd wordt; anders niemand (`ketens/plan.mjs:21`, `ketens/plan.mjs:63`). Hooguit vijf namen uit het verzoek (`ketens/routes.mjs:70`).
  - Duur: 480, 240, 120 of 60 minuten; anders 480 voor een locatie- of hele dag en 120 voor de rest (`ketens/plan.mjs:11`, `ketens/plan.mjs:18`, `ketens/plan.mjs:64`).
  - Niemand gekozen: geen momenten (`ketens/plan.mjs:66-67`). Zonder agenda-lezer is iedereen onbekend (`ketens/routes.mjs:75-76`).
  - Een concept alleen als er momenten zijn en elke onbekende agenda door de eigenaar is bevestigd (`ketens/plan.mjs:70-72`, `ketens/plan.mjs:77`).
  - Concepttekst in vaste vorm zonder model en zonder handtekening; onderwerp is de naam van de keten (hooguit 200 tekens) (`ketens/plan.mjs:27-32`, `ketens/plan.mjs:77`).
  - Het mailgesprek bij stap of keten: het nieuwste bericht van iemand naar wie eerder echt werd gemaild, anders het nieuwste verzonden bericht, anders wie het gesprek begon; nooit een bounce of het eigen domein (`ketens/plan.mjs:35-52`).
- **Gegevens:** leest `gebruiker`, `mail_threads`, `mail_messages`; agenda's via `agenda.mjs`.
- **Toets:** `ketens/toets.mjs:435-476`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ketenplan'`, `voorstel` | `ketens/routes.mjs:124`, `ketens/routes.mjs:71` |
| `planVoorstel`, `gesprekVan`, `conceptTekst`, `planTeam` | `ketens/plan.mjs:58`, `ketens/plan.mjs:35`, `ketens/plan.mjs:27`, `ketens/plan.mjs:14` |
| `ketenPlan` | `app.js:8463` |
