# WSC-24 De servicewerker: de schil zonder verbinding

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een servicewerker bewaart de pagina en haar scripts, zodat de schil ook zonder verbinding of bij een trage verbinding opent. Gegevens van de server komen nooit uit deze cache.
- **Stand in v1:** aan, zonder flag (`werk/scherm.js:5050-5053`). `[gecontroleerd]`.
- **Wie:** iedereen in een browser met servicewerkers.
- **Schermen:** geen.
- **Routes, functie of taak:** `GET /werk-sw.js` (`server.mjs:1223`); de registratie in `werk/scherm.js:5052-5053`; de werker `werk/sw.js`.
- **Regels:**
  - Scope: `/werk` waar de pagina onder `/werk` staat (`app.`, `portal.`); `/` op `service.`, `projecten.` en `support.`; anders geen registratie. Op `app.` en `portal.` nooit `/`, omdat daar de werker van Command of het portaal staat (`werk/scherm.js:5050-5053`).
  - Bij installeren bewaart de werker de schil en `DELEN` (`/werk.js`, `/werk-offline.js`, `/inbox.js`, `/dzt-app.css`, `/dzt-schil.js`, logo, iconen, manifest, vier lettertypen) in de cache `dzt-werk-3`; alleen een gewoon geslaagd antwoord zonder omleiding (`werk/sw.js:10-20`).
  - Bij activeren gaan oudere caches `dzt-werk-*` weg (`werk/sw.js:21-24`).
  - Nooit: een verzoek dat geen GET is, van een ander adres, onder `/api/`, `/werk-sw.js` zelf, of een andere pagina dan de schil (`werk/sw.js:29-32`).
  - De pagina: eerst het netwerk; komt er na 3000 ms niets, of een status 502 tot 530, dan de cache; zonder cache het antwoord van het netwerk (`werk/sw.js:48-57`).
  - Kwam de pagina uit de cache, dan komen haar scripts ook uit de cache (`uitCache`, alleen in het geheugen) (`werk/sw.js:25-26`, `werk/sw.js:34`, `werk/sw.js:44`).
  - De werker leest alleen uit zijn eigen cache, niet uit die van Uren of Command (`werk/sw.js:9`, `werk/sw.js:34`, `werk/sw.js:43`).
- **Gegevens:** de cache `dzt-werk-3` in de browser.
- **Toets:** `werk/toets-offline.mjs:131-132`, `werk/toets-offline.mjs:187-192`; `werk/toets.mjs:967-972`.
- **Zekerheid:** `[gecontroleerd]`; dat Home de werker van Service registreert (CLAUDE.md, fase 2) staat in de module home.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHIL`, `SCOPE`, `DELEN`, `goed` | `werk/sw.js:10-15` |
| De `fetch`-afhandeling | `werk/sw.js:27` |
| De registratie | `werk/scherm.js:5052` |
