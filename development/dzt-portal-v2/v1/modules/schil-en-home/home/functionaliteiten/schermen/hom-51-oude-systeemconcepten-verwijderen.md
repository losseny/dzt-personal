# HOM-51 Oude systeemconcepten uit Gmail verwijderen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een lijst van concepten die het systeem zelf in Gmail zette en die daar nog staan, oudste eerst. De eigenaar vinkt aan en verwijdert de gekozen in één keer.
- **Stand in v1:** aan (`portaal/portaal.js:2141-2209`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft; alleen als Gmail gekoppeld is (`portaal/portaal.js:2123`).
- **Schermen:** `/#concepten`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/v1/concepten/oud`, per concept `POST /api/v1/concepten/:id/verwijder` (`portaal/portaal.js:2148`, `portaal/portaal.js:2192`).
- **Regels:** Kies de oudste kiest hooguit het plafond dat de route meldt, of 40 zonder dat veld (`portaal/portaal.js:2154`, `portaal/portaal.js:2164`). Eén bevestiging, daarna 10 seconden aftellen met Ongedaan (`portaal/portaal.js:2166-2183`). Verwijderen gaat per concept na elkaar met een knop Stop na deze (`portaal/portaal.js:2184-2199`). Een concept dat veranderd of al weg is wordt overgeslagen; een andere weigering stopt de rij (`portaal/portaal.js:2195-2197`). Na afloop staat er hoeveel verwijderd, overgeslagen of onbekend zijn (`portaal/portaal.js:2200-2202`).
- **Gegevens:** Leest en schrijft via de mailmodule.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `oudeSysteemConcepten` | `portaal/portaal.js:2144` |
