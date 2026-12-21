# HRO-21 Offboarding in het menu en de toegang

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Offboarding staat in Command en in het portaalmenu onder Team, alleen voor de eigenaar. Voor ieder ander bestaat het niet.
- **Stand in v1:** aan; geen vlag. `/api/ik` zet `offboarding` voor de eigenaar zonder agent (`server.mjs:669`).
- **Wie:** alleen de eigenaar.
- **Schermen:** de lijst van schermen in Command (`app.js:254-255`); het overzicht van Command onder Team, met een omschrijving die een naam bevat (`app.js:554`, namen niet overgenomen); het portaalmenu `/command#offboarding` onder Team (`dzt-schil.js:690`, `dzt-schil.js:697`).
- **Routes, functie of taak:** de poort in beide routes (`offboarding/routes.mjs:75`).
- **Regels:**
  - De poort: `isFitEigenaar` en geen agent; anders 404 `onbekend` (`offboarding/routes.mjs:75`, `fit/routes.mjs:17`).
  - De agent nooit: `offboarding` staat in `AGENT_NOOIT` (`server.mjs:392-393`).
  - Op het portaaladres komt `/api/offboarding` langs het eerste slot als API van Command; het tweede slot laat alleen de eigenaar door (`server.mjs:1258`, `server.mjs:1404`, `server.mjs:1550`).
  - Niet op het toestel: `/api/offboarding` staat in `NIET_LOKAAL` (`offboarding/scherm.js:5`).
  - Zoeken doorzoekt Offboarding nooit (`zoek/zoek.mjs:19`; toets `zoek/toets.mjs:19`).
  - Wie er niet bij mag, laat Notion ook niet lezen (toets `offboarding/toets.mjs:192`).
- **Gegevens:** geen eigen.
- **Toets:** `offboarding/toets.mjs:184-192`, `offboarding/toets.mjs:246`, `portaal/toets.mjs:619` (het menu-item).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poort`, `AGENT_NOOIT`, `NIET_LOKAAL`, menu | `offboarding/routes.mjs:75`, `server.mjs:392`, `offboarding/scherm.js:5`, `dzt-schil.js:690` |
