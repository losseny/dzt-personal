# HOM-11 Seizoen: de ranglijst op Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De top vijf van het seizoen en de eigen plaats, met de prijs voor nummer één.
- **Stand in v1:** aan in de oude Home voor wie niet de rustige Home heeft (`portaal/portaal.js:799`). `[gecontroleerd]`.
- **Wie:** Iedereen voor wie `GET /api/seizoen` iets geeft.
- **Schermen:** Home, oude skin.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/seizoen` (`portaal/portaal.js:259`).
- **Regels:** De top vijf zonder wie buiten de prijs valt; de eigen rij komt erbij als die er niet in staat (`portaal/portaal.js:456-457`). Zonder beloning staat er een vaste tekst waarin een naam hard staat (`portaal/portaal.js:462`, naam niet overgenomen).
- **Gegevens:** Leest via de route van de module Seizoen; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rang`, `top` | `portaal/portaal.js:458`, `portaal/portaal.js:456` |
