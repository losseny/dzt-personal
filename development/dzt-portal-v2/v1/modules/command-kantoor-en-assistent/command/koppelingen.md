# Command: koppelingen

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

**Wat Command van een andere module gebruikt.**

| Module | Wat | Vindplaats |
|---|---|---|
| schil | `h`, `vul`, `toast` en het menu van het portaal uit `dzt-schil.js`; `/dzt-app.css`; `window.dztOffline` | `app.js:207`, `index.html:5`, `index.html:1874`, `app.js:197` |
| zoeken-en-inbox | `inbox.js` (het belletje), `zoek-scherm.js` (de zoekknop en het zoekvenster) | `index.html:1875`, `index.html:1887`, `zoek/scherm.js:58` |
| mail-kern | `mailweergave.js` (`globalThis.werklijst`) | `index.html:1876`, `app.js:5384` |
| offertes, facturen, inkoop | `sales-schermen.js`, `offertestatus.js`, `rekenaar.js`: de schermen Offertes, Facturen, Inkoop en Geld | `index.html:1875`, `index.html:1878`, `index.html:1880` |
| uren | `urenapp-logica.js` | `index.html:1879` |
| ritten-en-reiskosten | `ritten-schermen.js` (`RittenSchermen`) | `index.html:1881`, `app.js:1958-1962` |
| orders-en-po | `orders.js` (`window.dztOrders`) | `index.html:1882`, `app.js:2528` |
| werknemers-en-locatie | `locatie-scherm.js` (`globalThis.Aanwezig`, de chip en de rust) | `index.html:1884`, `app.js:7348` |
| prive | `financien-scherm.js` zet `SCHERMEN.financien` | `index.html:1885`, `financien/scherm.js:239` |
| hr-en-offboarding | `offboarding-scherm.js` zet `SCHERMEN.offboarding` | `index.html:1886`, `offboarding/scherm.js:181` |
| server en identiteit | `GET /api/ik`, `GET /api/lijsten`, `POST /auth/uit`, `GET /api/schakelaars`; het serveren van `/`, `/app.js`, `/jedag.js`, `/sw.js` en `/command`; de sloten | `app.js:6474`, `app.js:224`, `app.js:316`, `app.js:3182`, `server.mjs:1187-1202`, `server.mjs:1404`, `server.mjs:1550`, `server.mjs:1587` |
| vandaag-en-dag | `jedag.js` (sinds 21 december 2026 bij vandaag-en-dag): `globalThis.jeDag` met de voorstellen, de opening per moment, het dagplan, de autostand, naar huis, Flitsmeister, verversen en de bundel; Command laadt het vóór `app.js` en serveert het | `index.html:1877`, `jedag.js:854`, `app.js:7514`, `app.js:7564`, `app.js:7585`, `app.js:7590`, `app.js:7597`, `app.js:7611`, `app.js:7034`, `server.mjs:1196`; beschreven in VND-61 tot en met VND-65 |
| vandaag-en-dag | `GET/POST /api/open`, `GET /api/moment`, `GET /api/dag`, `GET /api/reis`, `POST /api/meeting`, `POST /api/voorbereiding`, `POST /api/onderweg`, `POST /api/afstand`, `POST /api/naarhuis`, `GET /api/tegel`, `GET /api/lijst`, `GET /api/routesteller`; het scherm Open (`toonOpen`) in het blad | `app.js:7423`, `app.js:7583`, `app.js:6978`, `app.js:7297`, `app.js:7303`, `app.js:7057`, `app.js:7115`, `app.js:7136`, `app.js:7168`, `app.js:3515-3521`, `app.js:3153`, `app.js:7336`; routes in `dag/` en `vandaag/` ([inventaris](../../../inventaris/routes/dag.md)) |
| kantoor-motor | `POST /api/kantoor` (een werkwoord van Chief, dan Ja); `kantoorVoorlees`, `spreek`, `kantoorHoofd` | `app.js:7487`, `app.js:7495`, `app.js:7368`, `jedag.js:70` |
| mail-weging-en-concepten | `POST /api/v1/threads/:id/ai-draft`, `GET /api/v1/drafts/:id`, teller `GET /api/v1/concepten?teller=1` | `app.js:7453`, `app.js:7362`, `app.js:341` |
| assistent-en-gesprek | Het scherm-kanaal `GET /api/scherm/stroom`, gestart bij de start; `praatBlok` en `assistent` op het startscherm | `app.js:3928-3935`, `app.js:6492`, `app.js:7342-7344`, `server.mjs:1591` |
| achtergrond-en-ai | `POST /api/v1/push` (vernieuwde inschrijving) | `sw.js:122-131` |
| prive (Fit) | `GET /api/fit` voor het moment sport | `app.js:6978`, `jedag.js:420-426` |
| de modules van alle schermen | Zie de tabel De schermen in `app.js` en hun module in [command.md](command.md) | `app.js:368` |

**Wat andere modules van Command gebruiken.**

De rijen over `jeDag` (Je dag, de microfoon, het gesprek en de toetsen in `vandaag/`) zijn op 21 december 2026 weggehaald: `jedag.js` hoort sinds het besluit van Losseny van die dag bij vandaag-en-dag (zie [koppelingen van vandaag-en-dag](../vandaag-en-dag/koppelingen.md)).

| Module | Wat | Vindplaats |
|---|---|---|
| alle schermen in `app.js` | `api()`, `venster`, `bevestig`, `vraagTekst`, `toon`, `menu`, `mag`, `isEigenaar`, `st` | `app.js:167`, `app.js:419`, `app.js:451`, `app.js:456`, `app.js:369`, `app.js:233`, `app.js:221`, `app.js:3124`, `app.js:219` |
| mail-kern, notities, uren, ritten, declaraties, werklijst | Haken voor offline: `WACHTBAAR`, `OVERLAY`, `KLAARZETTEN`, `NIET_LOKAAL` | `app.js:5094-5099`, `app.js:5340-5375`, `app.js:6344-6359` |
| marketing-en-content | Delen via `sw.js` naar `/content#gedeeld` | `sw.js:29-38` |

## Extern

| Wat | Richting | Vindplaats |
|---|---|---|
| Push-dienst van de browser | binnen via `push`; de inschrijving gaat naar de server | `sw.js:88-99`, `sw.js:122-131` |
| Google Maps | een link met alleen de bestemming (Navigeer), van de server | `sw.js:102`, `jedag.js:272-273` |
| Flitsmeister (Android-intent, Play Store als terugval) | alleen openen | `jedag.js:782` |
| Learning (`learning.dztechnologies.dev`) | link naar de handleidingen | `app.js:590` |
| Projecten (`projecten.dztechnologies.dev`) | link vanaf de klantkaart (module klanten) | `app.js:8791` |
| OpenStreetMap-tegels | via de server (`/api/tegel`), niet rechtstreeks | `app.js:7244-7250` |
| Teams, Meet, Zoom | een link uit de agenda | `jedag.js:329` |

## Claude (MCP)

Command heeft geen eigen MCP-tool. Het scherm-kanaal laat een gesprek met Claude een scherm in Command openen; dat hoort bij module
assistent-en-gesprek (`app.js:3917-3925`).
