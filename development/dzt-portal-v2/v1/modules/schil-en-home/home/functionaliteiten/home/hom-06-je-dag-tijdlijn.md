# HOM-06 Je dag: de afspraken van vandaag als tijdlijn

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De zakelijke afspraken van vandaag uit de eigen agenda op hun tijd, met een streep op nu en wat nu bezig is.
- **Stand in v1:** aan (`portaal/portaal.js:332-348`). `[gecontroleerd]`.
- **Wie:** Wie `uur.eigen` heeft (`portaal/portaal.js:261`).
- **Schermen:** Home, alle skins; in de persoonlijke Home ingeklapt achter Alle afspraken (zie HOM-30).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/agenda?van=&tot=&werktijd=1` (`portaal/portaal.js:261`).
- **Regels:** Alleen afspraken met de datum van vandaag, op begintijd (`portaal/portaal.js:335`). De regel nu staat voor de eerste afspraak die nog moet beginnen, of onderaan als alles voorbij is (`portaal/portaal.js:340`, `portaal/portaal.js:346`). Is de agenda niet gekoppeld, dan staat er een link naar Instellingen (`portaal/portaal.js:347`). De link Voorbereiding bij een afspraak met een notitie staat er alleen met `ik.command` (`portaal/portaal.js:344`). Tijden in de tijdzone Europe/Amsterdam (`portaal/portaal.js:334`).
- **Gegevens:** Leest via de agendaroute van de module Uren; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `afspr`, `lijnItems`, `dag` | `portaal/portaal.js:335`, `portaal/portaal.js:337`, `portaal/portaal.js:347` |
