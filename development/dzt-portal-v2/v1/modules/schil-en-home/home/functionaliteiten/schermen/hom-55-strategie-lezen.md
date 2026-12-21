# HOM-55 Strategie lezen en doorzoeken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De eigenaar leest zijn strategische vragen met advies en besluit, de strategiedocumenten en het panel. Hij zoekt erin. De inhoud is hier niet overgenomen.
- **Stand in v1:** aan (`portaal/portaal.js:2483-2515`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2790`); het commentaar zegt dat een ander van de route 404 krijgt (`portaal/portaal.js:1854-1855`).
- **Schermen:** `/#strategie`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/strategie` en `GET /api/strategie?q=` (`portaal/portaal.js:2498`).
- **Regels:** Alleen lezen: het scherm heeft geen knop om te schrijven (`portaal/portaal.js:2502-2511`). Zoeken wacht 400 ms na de laatste toets of gaat direct bij Enter (`portaal/portaal.js:2504-2505`). Alleen het antwoord op de laatste zoekvraag wordt getoond (`portaal/portaal.js:2496-2499`).
- **Gegevens:** Leest via de module Strategie.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `strategieScherm` | `portaal/portaal.js:2483` |
