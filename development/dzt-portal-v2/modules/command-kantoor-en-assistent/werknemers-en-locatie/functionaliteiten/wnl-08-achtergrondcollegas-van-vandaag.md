# WNL-08 Achtergrondcollega's van vandaag

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder de sessies toont het bord welke achtergrondtaken van het portaal vandaag een model aanriepen, hoe vaak en wanneer het laatst.
- **Stand in v1:** aan.
- **Wie:** de eigenaar, via het bord.
- **Schermen:** het blok "Achtergrondcollega's vandaag" op het scherm Werknemers, per taak een chip met naam, aantal en tijd; zonder regels "Vandaag nog geen achtergrondtaak met een model." (`portaal/portaal.js:1846-1848`).
- **Routes, functie of taak:** `maakAchtergrond` (`werknemers/routes.mjs:59-87`), als veld `achtergrond` in `GET /api/werknemers` (`werknemers/routes.mjs:98`).
- **Regels:**
  - Bron: het logbestand `server-<datum>.log` in de map `logs/` naast de repo (`werknemers/routes.mjs:66`, `werknemers/routes.mjs:89`). De datum is de UTC-datum (`toISOString`, `werknemers/routes.mjs:63`); `herstart.mjs` noemt het log op dezelfde manier (`herstart.mjs:55`).
  - Alleen regels met ` ai-meting ` en een veld `taak=` (1 tot 40 tekens) tellen; per taak het aantal en de tijd vooraan de regel van de laatste (`werknemers/routes.mjs:69-74`). Die regels schrijft `meetRegel` (`achtergrond.mjs:99`, `achtergrond.mjs:104`).
  - Gelezen als stroom vanaf de vorige positie, alleen hele regels (`werknemers/routes.mjs:60`, `werknemers/routes.mjs:66-67`, `werknemers/routes.mjs:76`).
  - Hooguit eens per 60 seconden per dag opnieuw gelezen; twee verzoeken tegelijk lezen één keer (`werknemers/routes.mjs:84-85`). Een nieuwe dag begint met een lege telling (`werknemers/routes.mjs:63`).
  - Geen log of een leesfout geeft wat al geteld was, of een lege lijst (`werknemers/routes.mjs:78`).
  - Gesorteerd op de laatste tijd, nieuwste eerst (`werknemers/routes.mjs:79`).
  - Alleen namen en getallen; het commentaar noemt een eigen tabel als dit over meer dagen moet (`werknemers/routes.mjs:56-57`).
- **Gegevens:** geen tabel; het serverlog.
- **Toets:** alleen dat `achtergrond` een lijst is (`werknemers/toets.mjs:154`); het lezen van het log is niet getoetst.
- **Zekerheid:** `[gecontroleerd]`. Waar `logs/` in productie staat en hoe lang logs blijven is niet nagelopen (`herstart.mjs:48` noemt een grens van 14 dagen) `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakAchtergrond` | `werknemers/routes.mjs:59` |
| `meetRegel` | `achtergrond.mjs:99` |
| De naam van het logbestand | `herstart.mjs:55` |
