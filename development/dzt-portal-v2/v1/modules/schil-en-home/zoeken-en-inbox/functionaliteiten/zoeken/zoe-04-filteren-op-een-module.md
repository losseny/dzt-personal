# ZOE-04 Filteren op één module

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker kiest één module en krijgt daarvan meer treffers; de andere modules worden alleen geteld, zodat de filterknoppen hun aantal houden.
- **Stand in v1:** aan.
- **Wie:** iedereen die mag zoeken.
- **Schermen:** de filterknoppen in het zoekvenster van Command ([ZOE-09](zoe-09-het-zoekvenster-in-command.md)).
- **Routes, functie of taak:** `GET /api/zoek` met de parameter `module` (`zoek/zoek.mjs:216`).
- **Regels:**
  - `module` moet een van de namen in `MODULES` zijn, anders 400 "onbekende module" (`zoek/zoek.mjs:167`, `zoek/zoek.mjs:218`).
  - De gekozen bron krijgt de limiet `MAX_GEFILTERD` = 50; elke andere bron krijgt limiet 1 (`zoek/zoek.mjs:36`, `zoek/zoek.mjs:191`).
  - Van de andere bronnen is `items` leeg; het aantal blijft (`zoek/zoek.mjs:193-194`).
  - Er is geen volgende pagina: meer dan 50 treffers van één module zijn niet op te vragen (`zoek/zoek.mjs:191`; er is geen parameter voor een beginpunt in `zoek/zoek.mjs:214-224`).
  - Vraagt iemand een module die hij niet mag zien, dan is die bron al weggefilterd; het antwoord bevat dan alleen de tellingen van de andere bronnen (`zoek/zoek.mjs:188-194`).
- **Gegevens:** als [ZOE-01](zoe-01-zoeken-door-alle-modules.md).
- **Toets:** `zoek/toets.mjs` (regel 106).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Limiet per bron | `zoek/zoek.mjs:191` |
| `MODULES` | `zoek/zoek.mjs:167` |
| `kies` in het scherm | `zoek/scherm.js:43` |
