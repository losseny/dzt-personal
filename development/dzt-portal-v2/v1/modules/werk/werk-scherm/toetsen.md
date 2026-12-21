# Werk-scherm: toetsen

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `werk/toets-offline.mjs` | ja (`package.json:18`) | De pure logica van `werk/offline.js` zonder browser: welke wijziging mag wachten, wat bewaard mag worden en wat eruit gaat, het verschil, de beslissing na een 409, de keuze Mijn of Hun versie, de uitslag per antwoord, de volgorde, de ronde, de termijn van 14 dagen (`werk/toets-offline.mjs:13-117`, `werk/toets-offline.mjs:147-172`, `werk/toets-offline.mjs:199-230`). Daarnaast tekstcontroles op de code: `api` in `scherm.js`, de timerkaart, de registratie van de werker, Delen, de balk, `onzeker`, `ververs`, `sw.js`, de volgorde van de scripts in `werk.html` en het manifest (`werk/toets-offline.mjs:121-145`, `werk/toets-offline.mjs:173-198`). Tot slot `isDicht` gelijk aan `DICHT` in `werk/kern.mjs` (`werk/toets-offline.mjs:233-239`) |
| `werk/toets.mjs` (module Service) | ja | De schil op `service.`, `projecten.` en `/werk`; de statische bestanden per adres; geen `/sw.js` van Command op `service.`; het manifest per adres (`werk/toets.mjs:952-985`) |
| `portaal/toets.mjs` (module home) | ja | De paden van Werk bestaan op het portaal (`portaal/toets.mjs:4`) |

**Wat de toetsen niet dekken, voor zover te zien:**

- De opslag in IndexedDB, `speel`, `ververs`, `bewaarProject` en `inRij` draaien niet: in node geeft `OFFLINE` alleen de logica terug (`werk/offline.js:142`). Een deel wordt alleen als tekst in de code gecontroleerd (`werk/toets-offline.mjs:174-177`, `werk/toets-offline.mjs:211-226`).
- De servicewerker draait niet in een toets; alleen tekstcontroles (`werk/toets-offline.mjs:189-192`).
- De router, het menu, Hulp, het sluiten van het blad en de foutmeldingen bij laden: geen toets gevonden.
- `md` (Markdown): geen toets gevonden.
- Volgens de documentatie zijn er proeven in een browser gedaan, niet op een echte telefoon (`CLAUDE.md:2249-2251`) `[alleen documentatie]`.
