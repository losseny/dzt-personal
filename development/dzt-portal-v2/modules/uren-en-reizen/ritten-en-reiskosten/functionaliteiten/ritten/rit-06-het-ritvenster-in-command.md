# RIT-06 Het ritvenster in Command

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het venster "Hoe ben je er gekomen?" om een rit te maken, aan te passen of weg te halen: vervoer, betaald met, bedrag, bestemming, km met een voorstel uit de route of de vorige keer, eerdere bestemmingen als snelkeuze, parkeerbonnen bij een auto; ingeklapt staan project, toelichting en een ander begin- of eindpunt.
- **Stand in v1:** aan in de code; opent vanuit `#uren` (doorgestuurd, `app.js:121`) en vanaf Open in Command (`app.js:7748-7751`, module Vandaag en dag). `[gecontroleerd]`.
- **Wie:** `rit.eigen`; het parkeerdeel alleen met `decl.eigen` (`app.js:1815`, `app.js:1845`).
- **Schermen:** Command, venster `ritVenster` (`app.js:1729-1883`).
- **Routes, functie of taak:** `POST /api/ritten` en `PUT /api/ritten/:id` (`app.js:1861-1862`), `DELETE /api/ritten/:id` (`app.js:1880`), `GET /api/ritvergoeding` (`app.js:1754`, RIT-07), `GET /api/ritafstand` (`app.js:1784`, RIT-12), `GET` en `PUT /api/mijnvertrekadres` (`app.js:1796-1797`, `app.js:1804`, RIT-11), `GET /api/declaraties` en `POST /api/declaraties/:id/rit` (`app.js:1830`, `app.js:1867`; module Declaraties).
- **Regels:**
  - Een nieuwe rit begint met het laatst gebruikte vervoer, anders eigen auto (`app.js:1731-1732`).
  - Bij een nieuwe rit volgt Betaald met het vervoer: eigen auto `geen`, auto van de zaak `tankpas`, huurauto `amex`, OV `prive`, fiets en meegereden `geen` (`app.js:1686`, `app.js:1736-1737`).
  - Km, de adresregel en het andere begin- of eindpunt staan alleen bij eigen auto, auto van de zaak, huurauto en anders (`app.js:1683`, `app.js:1840`); Betaald met staat niet bij `geen` en eigen auto (`app.js:1841`).
  - Een bekende bestemming vult de km van de vorige keer in (`app.js:1739-1744`); de snelkeuze toont hooguit zes eerdere bestemmingen (`app.js:1761-1768`).
  - Zonder km en zonder eerdere rit rekent het venster bij openen stil de route uit (`app.js:1804`).
  - Staat er die dag al een rit met km, dan waarschuwt het venster de terugweg niet twee keer te tellen (`app.js:1849-1850`, `app.js:1875`).
  - Een oude rit met eigen auto en een betaalwijze toont dat dat bedrag bij opslaan vervalt (`app.js:1810-1812`).
  - Een eigen terugweg zet de toelichting op "andere terugweg" (`app.js:1786`).
  - Km lezen: tot vier cijfers met één decimaal (`app.js:1690`, `app.js:1856`).
  - Parkeerbonnen: alleen bonnen van soort parkeren uit dezelfde week, koppelen en loskoppelen pas na opslaan van de rit en alleen met verbinding (`app.js:1828-1834`, `app.js:1863-1868`); "+ Parkeerbon" opent daarna het bonvenster (`app.js:1870`).
  - Weghalen staat alleen bij een bestaande rit (`app.js:1879`).
- **Gegevens:** via de routes `rit`, `declaratie`, `gebruiker_vertrekadres`.
- **Toets:** `toets.mjs:2235-2289` (het ritformulier aan de serverkant: km-vergoeding, eigen auto, parkeerbon); het venster zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ritVenster`, `BETAALD_BIJ`, `werkBedrag`, `bereken`, `opslaan`, `zicht` | `app.js:1729`, `app.js:1686`, `app.js:1749`, `app.js:1778`, `app.js:1852`, `app.js:1838` |
