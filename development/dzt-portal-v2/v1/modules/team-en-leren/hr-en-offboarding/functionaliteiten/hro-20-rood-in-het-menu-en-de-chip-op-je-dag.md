# HRO-20 Rood in het menu en de chip op Je dag

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** staat het stoplicht op rood, dan krijgt Offboarding een rode teller in het menu van Command en staat er een rode chip "Offboarding niet op schema" vooraan op Je dag.
- **Stand in v1:** aan; alleen met `ik.offboarding` (`app.js:346`, `app.js:3662`).
- **Wie:** alleen de eigenaar.
- **Schermen:** het menu van Command (teller); Je dag in Command (chip, `offboarding/scherm.js:175-179`).
- **Routes, functie of taak:** `GET /api/offboarding` zonder `?ververs` (`app.js:346`, `offboarding/scherm.js:176`).
- **Regels:**
  - De teller is 1 en rood als `sein` `rood` is, anders 0 (`app.js:345-346`); het scherm zelf zet dezelfde teller na elke lezing (`offboarding/scherm.js:163`).
  - De chip haalt de stand met `fetch` op, zodat het antwoord niet in de lokale kopie komt (`offboarding/scherm.js:174-178`).
  - Zonder bewaarde lezing leest ook deze aanvraag Notion (`offboarding/routes.mjs:84-86`).
  - Er gaat geen push of mail uit deze module (geen aanroep in `offboarding/`); volgens `CLAUDE.md:1864-1865` komt de push van een geplande taak, de voortgangscheck van de offboarding; die taak is in de gelezen code niet gevonden `[alleen documentatie]`.
- **Gegevens:** leest `instelling`.
- **Toets:** geen toets gevonden voor de teller en de chip.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| teller `offboarding`, `chip` | `app.js:346`, `offboarding/scherm.js:175` |
