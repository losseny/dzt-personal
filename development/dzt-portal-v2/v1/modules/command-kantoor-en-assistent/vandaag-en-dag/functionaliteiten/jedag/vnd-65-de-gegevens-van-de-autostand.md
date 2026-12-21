# VND-65 De gegevens van de autostand

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat de autostand in één blik toont, uitgerekend in de browser uit bestaande bronnen: het doel, de plek, nog N minuten, de aankomst, één let-op, de knoppen en een korte briefing om voor te lezen. Er is een vorm voor de terugweg naar huis of kantoor en een eenvoudige vorm voor in de auto zonder doel. Het tekenen doet de autostand van Command ([CMD-38](../../../command/functionaliteiten/startscherm/cmd-38-de-autostand.md)).
- **Stand in v1:** aan (`jedag.js:699-773`). `[gecontroleerd]`
- **Wie:** wie het startscherm opent.
- **Schermen:** de autostand op het startscherm (`app.js:7611`, `app.js:7153`, `autoEl` op `app.js:7164`).
- **Routes, functie of taak:** `autostand` (`jedag.js:721-773`), `autoEenvoudig` (`jedag.js:706-720`), `lijstZin` (`jedag.js:705`). De bronnen: `GET /api/moment`, `GET /api/dag`, de live rit uit `POST /api/onderweg`, de deelnemers uit `GET /api/lijst` en naar huis uit `POST /api/naarhuis` (`jedag.js:699-704`).
- **Regels:**
  - Alleen onderweg met een doel met tijd en titel; zonder doel maar in de auto de eenvoudige vorm; anders niets (het gewone scherm) (`jedag.js:721-723`).
  - Wat er niet is, valt weg; niets verzonnen (`jedag.js:703`).
  - Terugweg (naar huis, of naar kantoor na een afspraak van eerder): nooit een huisadres; het kantoor alleen als de server de plek meegaf; geen klantbriefing en geen live rit. De ring is de echte rijtijd naar huis; zonder antwoord geen getal. De QR parkeren van de afspraak van net blijft zolang de reservering loopt (`jedag.js:724-736`).
  - Aankomst: de live rit voor dit doel wint; anders vertrek plus reistijd, maar niet als die al voorbij is (`jedag.js:742-746`). Hoeveel van de rit gereden is, volgt uit de minuten en de reistijd (`jedag.js:747`).
  - Eén let-op van hooguit twee delen: eerst de zin over de receptie of balie uit de toegangsmail (hooguit 34 tekens), "ID mee", dan wat niet geregeld is (toegang, parkeren) (`jedag.js:748-759`, `jedag.js:770`).
  - De briefing: wie hij ziet (wie de toegang regelde, het aantal deelnemers met hun organisatie) en wat mee moet; zonder wie de eerste twee regels van de klantbriefing (`jedag.js:760-765`).
  - De QR-knoppen heten Toegang en Parkeren, Toegang eerst (`jedag.js:766-767`).
  - De titel is de klant uit de check of de briefing, anders de titel van de afspraak; de soort is Training of Afspraak (`jedag.js:741`, `jedag.js:768`). Volg mijn rit alleen als er verkeer is en het doel niet het kantoor is (`jedag.js:771`). "Daarna …" alleen na een afspraak van eerder (`jedag.js:772`).
  - De eenvoudige vorm: "In de auto" sinds een tijd, de eerstvolgende zakelijke afspraak, plek en Navigeer alleen als `/api/dag` een navigatielink gaf (dus nooit naar huis of privé), hooguit één urgente regel; zonder afspraak met plek de regel naar huis (`jedag.js:706-720`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1452-1480` (de autostand), `vandaag/toets-moment.mjs:637-692` (afronden, terugweg).
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `lijstZin`, `autoEenvoudig`, `autostand` | `jedag.js:705-773` |
