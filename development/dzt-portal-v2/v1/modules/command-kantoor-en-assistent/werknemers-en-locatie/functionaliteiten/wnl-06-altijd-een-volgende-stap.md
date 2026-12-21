# WNL-06 Altijd een volgende stap

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke sessie staat een mogelijke volgende stap, met wie hem moet zetten (de gebruiker of Claude).
- **Stand in v1:** aan.
- **Wie:** de eigenaar, via het bord.
- **Schermen:** op elke kaart van het scherm Werknemers als "Hierna" of "Jouw volgende stap" (`portaal/portaal.js:1813-1815`).
- **Routes, functie of taak:** `volgende` (`werknemers/kern.mjs:108-117`), meegegeven in `GET /api/werknemers` (`werknemers/routes.mjs:98`).
- **Regels:** een regel, geen AI (`werknemers/kern.mjs:105`). De eerste die past:
  1. stand `wacht`: de gebruiker, "Geef toestemming of beantwoord de vraag in de sessie" (`werknemers/kern.mjs:110`);
  2. stand `bezig`: Claude, met de lopende of de eerste open stap, anders "Werkt aan je vraag" (`werknemers/kern.mjs:111`);
  3. een vraag in de afsluiting: de gebruiker, met die vraag en de labels van de knoppen (`werknemers/kern.mjs:112`);
  4. een lopende of open stap: de gebruiker, "Laat Claude verder gaan met: …" (`werknemers/kern.mjs:113`);
  5. stand `gestopt`: de gebruiker, een nieuwe sessie beginnen (`werknemers/kern.mjs:114`);
  6. alle stappen af: de gebruiker, het resultaat controleren en de sessie archiveren (`werknemers/kern.mjs:115`);
  7. anders: "Geef Claude een klus" (`werknemers/kern.mjs:116`).
  - Het scherm wijkt af bij `bezig`: daar toont het als "Hierna" de eerste open stap ná de lopende stap, of niets (`portaal/portaal.js:1793-1795`).
- **Gegevens:** de velden `stand`, `taken` en `afsluiting` van `ai_sessie`.
- **Toets:** `werknemers/toets.mjs:46-55`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgende` | `werknemers/kern.mjs:108` |
| `hierna` op het scherm | `portaal/portaal.js:1794` |
