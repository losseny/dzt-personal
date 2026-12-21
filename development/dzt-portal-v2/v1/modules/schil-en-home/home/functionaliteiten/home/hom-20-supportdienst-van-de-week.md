# HOM-20 Wie deze week de supportmeldingen heeft

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén regel met de naam van wie deze week de supportdienst heeft.
- **Stand in v1:** aan (`portaal/portaal.js:224-230`). `[gecontroleerd]`.
- **Wie:** Op Home wie `werk.gebruiken` heeft (`portaal/portaal.js:253`); op Team iedereen met het teambord (`portaal/portaal.js:1448`).
- **Schermen:** Home (`portaal/portaal.js:786`, `portaal/portaal.js:799`) en Team.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/supportdienst` (`portaal/portaal.js:228`).
- **Regels:** Alleen als de route `dienst_naam` geeft; anders leeg (`portaal/portaal.js:228`).
- **Gegevens:** Leest via de route van de module Werk; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `supportDienst` | `portaal/portaal.js:226` |
