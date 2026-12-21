# SVC-41 Het rooster en Nog niet opgepakt

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bovenaan Wie doet wat: wie deze week support heeft (of de vervanger als die afwezig is), de tickets die nog niemand oppakte met de klok in werkuren en Ik pak hem op, het rooster voor deze en de komende 5 weken en de cijfers van de laatste 4 weken.
- **Stand in v1:** achter `werk`; het blok staat er ook met de escalatie uit (`werk/scherm.js:1481`). `[gecontroleerd]`.
- **Wie:** lezen iedereen met toegang die Wie doet wat ziet (`werk.gebruiken`); het rooster zetten alleen `cc.eigenaar` of de rol techlead, nooit de agent (`werk/escalatie.mjs:204-206`, `werk/escalatie.mjs:239`).
- **Schermen:** het blok Support deze week in Wie doet wat (`werk/scherm.js:1456-1487`, `werk/scherm.js:3405`).
- **Routes, functie of taak:** `GET /api/supportdienst` (`werk/escalatie.mjs:213-235`), `PUT /api/supportdienst` (`werk/escalatie.mjs:238-250`).
- **Regels:** per week (een maandag) één verantwoordelijke en een vervanger (`migraties/1390-support-escalatie.sql:7-12`). Zonder `gebruiker_id` wordt de week gewist (`werk/escalatie.mjs:241`). Beide uit het team (`werk.gebruiken` of `werk.eigen`); de vervanger is een ander; een stagiair alleen met een vervanger die geen stagiair is (`werk/escalatie.mjs:242-246`). Wie nu Afwezig staat in het teambord, wordt vervangen (`werk/escalatie.mjs:76-81`). Nog niet opgepakt: open tickets zonder eigenaar, niet in Backlog of de stagepool, die tellen (prioriteit urgent of hoog, een klant, of bron mail), hooguit 200, met werkminuten en trap (`werk/escalatie.mjs:34`, `werk/escalatie.mjs:39`, `werk/escalatie.mjs:84-88`). Cijfers per week: binnen, mediane werktijd tot oppakken, hoeveel trap 2 en 3 haalden, wie support had (`werk/escalatie.mjs:220-230`).
- **Gegevens:** leest en schrijft `support_dienst`; leest `werkitem`, `support_escalatie`, `teambord_modus`, `care_contract`, `gebruiker`.
- **Toets:** `werk/toets-escalatie.mjs` (het rooster).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakEscalatieRoutes`, `magRooster`, `dienstNu`, `nietOpgepakt` | `werk/escalatie.mjs:210`, `werk/escalatie.mjs:206`, `werk/escalatie.mjs:76`, `werk/escalatie.mjs:84` |
| `supportBlok` | `werk/scherm.js:1456` |
