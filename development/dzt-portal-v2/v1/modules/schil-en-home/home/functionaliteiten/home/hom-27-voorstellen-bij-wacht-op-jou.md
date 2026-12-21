# HOM-27 Voorstellen bij Wacht op jou

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De mailvoorstellen en de Kantoor-voorstellen die op een klik van de eigenaar wachten staan als regels in Wacht op jou en tellen mee in de teller.
- **Stand in v1:** aan (`portaal/portaal.js:164-176`). `[gecontroleerd]`.
- **Wie:** De eigenaar met de rustige Home.
- **Schermen:** Home, het paneel Wacht op jou; elke regel gaat naar `#concepten`.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/v1/concepten` en `GET /api/kantoor` (`portaal/portaal.js:166`).
- **Regels:** Verborgen voorstellen tellen niet (`portaal/portaal.js:169`). Een voorstel ouder dan zeven dagen staat samen als één regel en telt niet mee in de teller (`portaal/portaal.js:169-170`, `portaal/portaal.js:174-175`). Hooguit vijf voorstellen bij naam, daarna één regel met het aantal meer (`portaal/portaal.js:172-173`). De Kantoor-voorstellen staan als één regel met hun aantal (`portaal/portaal.js:175`).
- **Gegevens:** Leest via de mailmodule en het Kantoor; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok in `eigenaarBlokken` | `portaal/portaal.js:166-176` |
| `bijWacht` | `portaal/portaal.js:372` |
