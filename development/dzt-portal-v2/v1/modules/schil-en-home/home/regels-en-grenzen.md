# Home: regels en grenzen

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Alleen lezen op de eigen routes

- `GET /api/sectie` en `GET /api/volgende` schrijven niets en gebruiken geen model. Het commentaar noemt dat zo en de code heeft geen schrijvende query (`sectie/sectie.mjs:6`, `sectie/sectie.mjs:71-76`, `volgende/volgende.mjs:4`) `[gecontroleerd]`.
- De module schrijft geen audit-acties: in `sectie/sectie.mjs` en `volgende/volgende.mjs` staat geen aanroep van `audit` `[gecontroleerd]`. Schrijfacties vanaf de schermen worden vastgelegd door de route die ze uitvoert, in de module van die route `[onbekend]` per route.

## Kies je dashboard schrijft

- De routes van Kies je dashboard zijn de enige van de module die schrijven: `POST /api/dashboardkeuze` schrijft of wist de eigen rij in `dashboard_keuze` (`kantoor/dashboardkeuze.mjs:59-62`). Een regel, geen model (`kantoor/dashboardkeuze.mjs:6`).
- Geen audit; het log noemt alleen id, rol en het aantal borden (`kantoor/dashboardkeuze.mjs:63`).
- Het agent-account en de rollen partner, marketing, klant en finance krijgen 404 (`kantoor/dashboardkeuze.mjs:14`, `kantoor/dashboardkeuze.mjs:35`).
- De telling met namen alleen voor de eigenaar (`kantoor/dashboardkeuze.mjs:40-47`); de rijbeveiliging dwingt de eigen rijen af (`migraties/1326-dashboardkeuze.sql:13-17`).

## Rechten gelden via de bron

- Een getal komt uit een bestaande route met dezelfde gebruiker (`intern`), zodat de rechten van die route gelden (`sectie/sectie.mjs:57`, `volgende/volgende.mjs:37`, `server.mjs:1056`, `server.mjs:1058`).
- Een bron die niet mag of faalt geeft een tegel zonder getal of een stapel die niet meetelt, nooit een fout voor het geheel (`sectie/sectie.mjs:50-56`, `volgende/volgende.mjs:30-36`).
- Wie niet mag, krijgt 404 met `onbekend`, geen 403 (`sectie/sectie.mjs:43-47`, `volgende/volgende.mjs:29`).
- Geld alleen voor de eigenaar: de sectie Bedrijf leest facturen alleen voor hem (`sectie/sectie.mjs:134-135`); de sectie Sales en de sectie Communicatie bestaan voor ieder ander niet (`sectie/sectie.mjs:47`).
- De enige query van de module beperkt een ander dan de eigenaar tot tickets op zijn eigen naam (`sectie/sectie.mjs:72`, `sectie/sectie.mjs:76`) en draait alleen als Mijn werk lukte (`sectie/sectie.mjs:71`).

## Het portaaladres

- Op `portal.dztechnologies.dev` bestaat een pad alleen als het in `portaalMag` staat, in de lijst voor de eigenaar of in `commandOpPortaal`; anders 404 (`server.mjs:1404`). Voor een ander dan de eigenaar geldt daarna een tweede slot (`server.mjs:1550`).
- De schermen in `portaal/portaal.js` keuren in de browser op `ik.command`, rol of recht (`portaal/portaal.js:2784-2803`). Dat is geen beveiliging: de route keurt zelf.

## Privacy en logboek

- In het log van de twee routes staan alleen de naam van de bron en een foutcode (`sectie/sectie.mjs:53`, `volgende/volgende.mjs:33`).
- De browser logt bij een mislukte lading alleen de statuscode (`portaal/portaal.js:2805`).
- Mailtekst in het blad van een zaak gaat als tekst in het scherm, nooit als HTML (`portaal/portaal.js:1065-1066`).
- Een link uit een nieuwsbericht of uit een pushbericht wordt alleen gevolgd als hij aan een vast patroon voldoet (`portaal/portaal.js:1139`, `portaal/sw.js:13-14`).
- De profielfoto wordt in de browser verkleind; het origineel wordt niet verstuurd (`portaal/portaal.js:1282-1292`).
- Notities, HR, Strategie, Offertes en Kansen staan niet in de lijst van paden die Home zonder verbinding mag tonen (`portaal/portaal.js:12-13`).

## Niets vanzelf

- Versturen en verwijderen van een concept vraagt een eigen klik, een bevestiging en tien seconden met Ongedaan (`portaal/portaal.js:1994-2003`).
- De weg-rij schrijft pas vijf seconden na de laatste klik; Ongedaan schrijft niets (`portaal/portaal.js:1085`, `portaal/portaal.js:1088-1094`).
- Toegang tot het klantportaal geven verstuurt niets; uitnodigen is een aparte klik (`portaal/portaal.js:1928-1929`).

## Gelijktijdig wijzigen

- Een ticket vanaf Home wordt vlak voor het schrijven opnieuw gelezen voor de `row_version`; een 409 komt terug als melding (`portaal/portaal.js:1154-1161`).
- Een notitie stuurt de `row_version` mee; bij een 409 stopt het automatische bewaren (`portaal/portaal.js:2268-2275`).
- Een voorstel stuurt de revisie mee (`portaal/portaal.js:2084`, `portaal/portaal.js:2094`); een concept in Gmail stuurt `messageId` en `hash` mee (`portaal/portaal.js:2026`, `portaal/portaal.js:2033`).
- Alleen de laatste routewissel of zoekvraag mag tekenen (`portaal/portaal.js:2773-2777`, `portaal/portaal.js:2220-2224`, `portaal/portaal.js:2496-2499`, `portaal/portaal.js:2465`).
