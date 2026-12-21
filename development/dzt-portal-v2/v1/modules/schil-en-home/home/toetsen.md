# Home: toetsen

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `portaal/toets.mjs` | ja (`package.json:18`) | Wat op het portaaladres bestaat via `portaalMag` en `portaalEigenaarMag` (`portaal/toets.mjs:1-47`); delen (`:53`); de lichte stand (`:107`); `dztOffline` uit `dzt-schil.js` (`:125`); Wacht op jou (`:485`); Klaargezet (`:520`); de datumkiezer (`:533`); de weg-rij van Home (`:574`); wie van Command naar welke portaalplek gaat (`:606`) |
| `sectie/toets.mjs` | ja (`package.json:18`) | De leesroute zonder database, met een nagemaakte `intern` en database: de rekenhulpen (`:45`); Werk voor de eigenaar (`:51`) en voor het team (`:63`); 404 voor Sales en Communicatie, de agent en een onbekende sectie (`:72`); Bedrijf met geld alleen voor de eigenaar (`:81`); Sales en Communicatie voor de eigenaar (`:93`); een bron die faalt (`:104`) |
| `volgende/toets.mjs` | ja (`package.json:18`); los met `npm run toets:volgende` | De functie `stapels` (`:7-9`) en de kleurregel uit `dzt-schil.js` (`:11-22`) |
| `toets.mjs` | ja (`package.json:18`) | Het veld `homeDagproef` in `GET /api/ik`: alleen de eigenaar op zijn eigen id (`toets.mjs:238-250`) |
| `kantoor/toets-dashboardkeuze.mjs` | ja (`package.json:18`; geen eigen `toets:`-script gevonden) | Sinds 21 december 2026 bij deze module. De routes van Kies je dashboard met een eigen database in het toets-cluster (`:4-7`): `keurBorden` en `telling` (`:10-19`); partner en agent 404, een verkeerde rol en een onbekend veld 400 (`:34-38`); kiezen, aanpassen, intrekken en dat een kiezer geen telling en niet de keuze van een ander ziet (`:40-47`); de telling met namen voor de eigenaar (`:49-56`); het log (`:57`). Op 21 december 2026 helemaal gelezen |

Van `portaal/toets.mjs` en `sectie/toets.mjs` zijn de koppen van de blokken gelezen, niet elke bewering. Tussen de regels 135 en 485 van `portaal/toets.mjs` zijn geen koppen gezien met het gebruikte zoekpatroon; wat daar staat is niet gelezen.

## Wat de toetsen niet dekken, voor zover te zien

- De schermen in een browser: `portaal/portaal.js` (de router, de drie vormen van Home, alle schermen achter een hash) en `kies/scherm.js`.
- Kies je dashboard: de opmerking van meer dan 500 tekens en de slotregel voor het portaaladres; geen blok gezien in `kantoor/toets-dashboardkeuze.mjs`.
- De poort van `GET /api/volgende` (alleen de eigenaar, 404 voor een ander): `volgende/toets.mjs` roept alleen `stapels` aan.
- De sectie Team: geen eigen blok gezien in `sectie/toets.mjs`.
- `portaal/sw.js` en het manifest.
- De knop Volgende in `dzt-schil.js`.
- De opdracht `home` in `scripts/uren.mjs`.
- Een groot deel van `portaal/toets.mjs` toetst onderdelen van andere modules (het slot in `server.mjs`, de lichte stand, `dztOffline` en de datumkiezer in `dzt-schil.js`).
