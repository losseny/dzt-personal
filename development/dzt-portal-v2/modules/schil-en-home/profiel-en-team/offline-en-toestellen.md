# Profiel en team: offline en toestellen

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Offline

- De pagina van het portaal meldt een lijst paden aan bij `dztOffline.pagina`; daarin staan van deze module `/api/seizoen`, `/api/jedag` en `/api/profiel` (`portaal/portaal.js:12`). Het mechanisme zelf (kopie, wachtrij, opruimen) hoort bij de modules `schil` en `home` en is hier niet gelezen. `/api/profielen`, `/api/wieiswaar` en `/api/aanwezigheid` staan niet in die lijst.
- De toets van het portaal gebruikt `/api/jedag` als voorbeeld van een pad dat een kopie krijgt (`portaal/toets.mjs:149-187`); wat die toets precies beweert is niet nagelopen `[onbekend]`.
- Het dashboard en het board hebben geen eigen offline: bij een fout toont het dashboard dat er geen verbinding is en probeert het opnieuw bij de volgende ronde (`kantoorscherm/scherm.js:118-120`, `kantoorscherm/scherm.js:126`); het board toont de foutmelding (`kantoorscherm/board.js:11`, `kantoorscherm/board.js:22`).
- Het scherm van de watchtower in Command houdt rekening met een oude kopie op het toestel zonder het veld `dagen` (`app.js:1478`).

## Wat er op het toestel gebeurt

| Wat | Vindplaats |
|---|---|
| De profielfoto wordt in de browser verkleind; het origineel wordt niet verstuurd | `portaal/portaal.js:1282-1292` |
| De browser mag een profielfoto een dag bewaren; een nieuw stempel in het adres haalt de nieuwe foto op | `profiel/routes.mjs:95`, `dzt-schil.js:598` |
| Het dashboard vraagt de browser het scherm aan te houden (`wakeLock`) | `kantoorscherm/scherm.js:32-34` |
| Het dashboard speelt de toon van het alarm pas nadat het scherm één keer is aangeraakt; daarvoor staat de knop Tik voor geluid | `kantoorscherm/scherm.js:26-27`, `kantoorscherm/scherm.js:125`, `kantoorscherm/scherm.html:65` |
| Het dashboard schakelt bij een smal scherm naar vlakken onder elkaar | `kantoorscherm/scherm.html:18` |
| De seizoensmelding gaat per toestel: alleen een toestel met `push_toestel.seizoen` aan krijgt hem | `seizoen/push.mjs:33-34`, `seizoen/push.mjs:48-49` |
| Op de pagina Profiel staat de kaart Dit toestel (beginscherm, vaste opslag, gebruik); die hoort bij de module `home` | `portaal/portaal.js:1335-1344` |

## Botsingen

Er is in deze module geen wachtrij en geen versienummer per rij gevonden: het profiel, de eigen stand, de beloning en de moeilijkheid worden overschreven door de laatste die opslaat (`profiel/routes.mjs:69-71`, `kantoorscherm/routes.mjs:144-145`, `seizoen/routes.mjs:68`, `seizoen/routes.mjs:74`). Het doel van de week wordt alleen overschreven zolang het niet af is (`team/jedag.mjs:233`).
