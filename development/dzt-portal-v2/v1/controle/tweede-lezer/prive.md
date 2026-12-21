# Tweede lezer: prive

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 138 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [PRV-24 Leren: een vraag stellen over een stuk](../../modules/prive/prive/functionaliteiten/groei-leren/prv-24-vraag-over-een-stuk.md) | Routes, functie of taak | `beantwoordVraag` (`groei/leren.mjs:354-366`), | klopt | `export async function beantwoordVraag` staat op `groei/leren.mjs:354` en loopt tot en met 366. |
| 2 | [PRV-09 Fit: agenda-waarneming van de gekoppelde trainingen](../../modules/prive/prive/functionaliteiten/fit/prv-09-agenda-waarneming.md) | Routes, functie of taak | achtergrondtaak `fit-agenda`, elke `30 * 60_000` ms (`server.mjs:2053-2057`) | klopt | `elke('fit-agenda', 30 * 60_000, ...)` op `server.mjs:2053`; de taak roept `fitWaarneming` aan en sluit op 2057. |
| 3 | [PRV-18 Groei: de gewoontetracker](../../modules/prive/prive/functionaliteiten/groei/prv-18-gewoontetracker.md) | Stand in v1 | achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`). | klopt | `('cc.groei', false, ...)` op `migraties/605-groei.sql:74`; de routes van Groei toetsen die flag (`groei/routes.mjs:19`). |
| 4 | [PRV-24 Leren: een vraag stellen over een stuk](../../modules/prive/prive/functionaliteiten/groei-leren/prv-24-vraag-over-een-stuk.md) | Routes, functie of taak | `POST /api/leren/:id/vraag` (`groei/leren.mjs:583-605`) | klopt | De route begint op `groei/leren.mjs:583` en sluit op 603; 604 is leeg en 605 is al het commentaar van de volgende route. Het bereik is twee regels te ruim, de inhoud klopt. |
| 5 | [PRV-06 Fit: gegevens exporteren](../../modules/prive/prive/functionaliteiten/fit/prv-06-gegevens-exporteren.md) | Stand in v1 | achter de flag `cc.fit` (false, `migraties/502-fit.sql:159`). | klopt | `('cc.fit', false, ...)` op `migraties/502-fit.sql:159`; `GET /api/fitexport` gaat via dezelfde `poort` met `FIT_VLAG` (`fit/routes.mjs:23`, `fit/routes.mjs:53`). |
| 6 | [PRV-03 Fit: plan en weekstand bekijken](../../modules/prive/prive/functionaliteiten/fit/prv-03-plan-en-weekstand-bekijken.md) | Schermen | Command `#fit`, `toonFit` (`app.js:9815-9894`) | klopt | `async function toonFit` van `app.js:9815` tot de sluitende accolade op 9894; `#fit` hoort er via `SCHERMEN` bij (`app.js:368`). |
| 7 | [PRV-22 Leren: gelezen, antwoord, oordeel en herhaling](../../modules/prive/prive/functionaliteiten/groei-leren/prv-22-gelezen-antwoord-oordeel-herhaling.md) | Schermen | Learning, de CEO-route (`learning.js:203-205`, module Learning). | klopt deels | Op `learning.js:203-205` staan het commentaar over de CEO-route en de functie `ceoDoe`, die naar `POST /api/leren` stuurt (de sluitende accolade staat op 206). Het scherm zelf met de knoppen voor gelezen, antwoord, oordeel en herhaling staat elders: `learning.js:870`, `learning.js:920-932`. |
| 8 | [PRV-23 Leren: eigen boeken toevoegen en weghalen](../../modules/prive/prive/functionaliteiten/groei-leren/prv-23-eigen-boeken.md) | Wie | de eigenaar; ook `npm run groei -- boeken-import` (`scripts/groei.mjs:6-7`, PRV-02). | klopt | Het gebruikscommentaar op `scripts/groei.mjs:6-7` noemt `run groei -- boeken-import [map]` (met `npm --prefix`). |
| 9 | [PRV-10 Verbouwing: het bord bekijken en de woning beginnen](../../modules/prive/prive/functionaliteiten/verbouwing/prv-10-bord-bekijken-en-woning-beginnen.md) | Stand in v1 | achter de flag `cc.verbouwing` (false, `migraties/602-verbouwing.sql:61`) | klopt | `('cc.verbouwing', false, ...)` op `migraties/602-verbouwing.sql:61`; de routes toetsen `VERBOUWING_VLAG` (`verbouwing/routes.mjs:15`). |
| 10 | [PRV-10 Verbouwing: het bord bekijken en de woning beginnen](../../modules/prive/prive/functionaliteiten/verbouwing/prv-10-bord-bekijken-en-woning-beginnen.md) | Routes, functie of taak | `GET /api/verbouwing` (`verbouwing/routes.mjs:64-77`) | klopt | `'GET /api/verbouwing'` op `verbouwing/routes.mjs:64`, alleen-lezen-transactie, sluit op 77. |
| 11 | [PRV-16 Groei: stappen lezen en beheren](../../modules/prive/prive/functionaliteiten/groei/prv-16-stappen-lezen-en-beheren.md) | Schermen | Command `#groei`: de leesstand (`grStapVenster`, `grLeesTeken`, `app.js:9437-9519`) met het antwoord inspreken of typen | klopt | `grStapVenster` op `app.js:9437`, `grLeesTeken` op 9442 tot 9517, met microfoon en tekstveld voor het antwoord (rond 9477-9480). Het bereik loopt twee regels door tot het commentaar van `grAanpassen`. |
| 12 | [PRV-36 Financiën kort op Je dag en op Home](../../modules/prive/prive/functionaliteiten/financien/prv-36-financien-kort.md) | Routes, functie of taak | `GET /api/financienkort` (`financien/routes.mjs:102-113`) | klopt | `'GET /api/financienkort'` van `financien/routes.mjs:102` tot 113. |
| 13 | [PRV-21 Leren: het traject bekijken en een stuk lezen](../../modules/prive/prive/functionaliteiten/groei-leren/prv-21-traject-bekijken-en-stuk-lezen.md) | Stand in v1 | achter de flags `cc.groei` en `groei.leren` (beide false, `migraties/605-groei.sql:74`, `migraties/607-groei-leren.sql:76`); | klopt | `('cc.groei', false, ...)` op `migraties/605-groei.sql:74` en `('groei.leren', false, ...)` op `migraties/607-groei-leren.sql:76`; `groei/leren.mjs:28` en 33 gebruiken beide. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 12 |
| klopt deels | 1 |
| klopt niet | 0 |

De regelnummers kloppen bijna overal; twee bereiken lopen twee regels door tot in het commentaar van het volgende onderdeel, zonder dat de inhoud daardoor fout wordt. De enige afwijking is een scherm-vindplaats die naar de handler wijst in plaats van naar de knoppen op het scherm.
