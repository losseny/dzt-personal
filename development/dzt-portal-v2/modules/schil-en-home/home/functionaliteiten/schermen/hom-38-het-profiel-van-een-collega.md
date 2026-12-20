# HOM-38 Het profiel van een collega lezen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het profiel van een collega, alleen lezen, met telefoon en e-mail als links.
- **Stand in v1:** aan (`portaal/portaal.js:1353-1370`). `[gecontroleerd]`.
- **Wie:** Wie `GET /api/profiel/:id` mag lezen. De knop Foto weghalen staat er alleen als de route `magFotoWeg` meldt (`portaal/portaal.js:1361`).
- **Schermen:** `/#profiel/<id>`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/profiel/:id`, `DELETE /api/profielfoto/:id` (`portaal/portaal.js:1357`, `portaal/portaal.js:1363`).
- **Regels:** Een 403 of 404 geeft de tekst dat het profiel niet (meer) bestaat (`portaal/portaal.js:1357`). Is het het eigen profiel, dan gaat de hash naar `#profiel` (`portaal/portaal.js:1358`).
- **Gegevens:** Leest via de module Profiel.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `collega` | `portaal/portaal.js:1353` |
