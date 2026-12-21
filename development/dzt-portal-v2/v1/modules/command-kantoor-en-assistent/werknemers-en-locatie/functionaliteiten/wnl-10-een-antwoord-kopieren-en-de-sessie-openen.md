# WNL-10 Een antwoord kopiëren en de sessie openen

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vraagt een sessie iets met knoppen, dan kopieert een tik op een knop van de kaart dat label naar het klembord, om in de sessie te plakken. Een link opent de sessie in Claude.
- **Stand in v1:** aan.
- **Wie:** de eigenaar, via het bord.
- **Schermen:** de kaart op het scherm Werknemers (`portaal/portaal.js:1815`, `portaal/portaal.js:1817`).
- **Routes, functie of taak:** geen route; `kopieer` (`portaal/portaal.js:1796-1797`).
- **Regels:**
  - Knoppen staan er alleen als de volgende stap labels van knoppen heeft (`portaal/portaal.js:1815`, `werknemers/kern.mjs:112`).
  - Een tik schrijft het label naar het klembord en toont "Gekopieerd: plak het in de sessie."; zonder klembord "Kopiëren lukte niet. Typ het antwoord zelf in de sessie." (`portaal/portaal.js:1796-1797`). Er gaat niets naar de sessie.
  - Open sessie linkt naar `https://claude.ai/code/<link>` in een nieuw tabblad als de sessie een Remote Control-id heeft; anders staat er "Zoek op titel in de zijbalk" (`portaal/portaal.js:1817`).
- **Gegevens:** de velden `afsluiting` en `link` van `ai_sessie` (`migraties/1295-werknemers-link.sql:3`).
- **Toets:** geen toets gevonden voor het scherm; de link in het sein: `werknemers/toets.mjs:43-44`, `werknemers/toets.mjs:70`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kopieer` | `portaal/portaal.js:1796` |
| Open sessie | `portaal/portaal.js:1817` |
