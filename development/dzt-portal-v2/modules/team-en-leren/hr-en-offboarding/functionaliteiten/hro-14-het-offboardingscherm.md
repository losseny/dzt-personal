# HRO-14 Het offboardingscherm

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm dat zegt of een overdracht op schema ligt en wat vandaag moet. Bovenaan het stoplicht met de redenen en het aantal werkdagen tot de laatste werkdag; daaronder de deadlines, Vandaag (de open taken van de lopende week), een matrix van producten, de blokkades (open taken uit voorbije weken), het logboek en de knoppen Ververs, Open in Notion en Open in Linear. Na de laatste werkdag alleen "Afgerond", de eindstand van de matrix en het logboek.
- **Stand in v1:** aan; geen vlag (`server.mjs:669`, `offboarding/scherm.js:181`).
- **Wie:** alleen de eigenaar (HRO-21).
- **Schermen:** Command `#offboarding` (`SCHERMEN.offboarding`, `offboarding/scherm.js:181`), geladen via `/offboarding-scherm.js` (`index.html:1886`, `server.mjs:1199`); op het portaal als `/command#offboarding` (`dzt-schil.js:690`).
- **Routes, functie of taak:** `GET /api/offboarding` (`offboarding/routes.mjs:81`); het antwoord komt uit `beeld` (`offboarding/kern.mjs:161-191`) met de links naar Notion en Linear en de stand van de lezing (`offboarding/routes.mjs:76-78`); het scherm `toon` (`offboarding/scherm.js:146-172`).
- **Regels:**
  - De server rekent, het scherm toont (`offboarding/scherm.js:2-3`).
  - Het scherm schrijft nooit over een ander scherm heen: alleen als de hash met `#offboarding` begint (`offboarding/scherm.js:48`, `offboarding/scherm.js:148`).
  - Zonder producten (nog nooit gelezen of geen model) een foutkaart met "Opnieuw lezen" en "Open in Notion" (`offboarding/scherm.js:164-168`).
  - Vandaag toont hooguit drie open taken (`offboarding/kern.mjs:184`); de matrix heeft vijf kolommen met ja, deels, nee, n.v.t. of onbekend per cel en details bij een tik (`offboarding/scherm.js:121-132`, `offboarding/kern.mjs:150-153`); het logboek toont er vijf en de rest onder "Alles" (`offboarding/scherm.js:139-144`).
  - Taken langer dan twee regels klappen open op een tik (`offboarding/scherm.js:78-80`).
  - Bij een 404 "Offboarding bestaat hier niet."; zonder verbinding de melding dat Offboarding bewust niet op het toestel staat (`offboarding/scherm.js:156`).
  - De titel komt van de server; `scherm.js` bevat geen namen volgens het commentaar (`offboarding/scherm.js:1`). De kolomnamen in `scherm.js` bevatten wel namen (`offboarding/scherm.js:44-45`, namen niet overgenomen).
  - De link naar Linear en de id van de Notion-pagina staan hard in de code (`offboarding/kern.mjs:15-18`, namen niet overgenomen).
- **Gegevens:** leest `instelling` (sleutel `offboarding`).
- **Toets:** `offboarding/toets.mjs:94-128` (het scherm op vaste dagen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/offboarding'`, `antwoord`, `beeld`, `toon` | `offboarding/routes.mjs:81`, `offboarding/routes.mjs:76`, `offboarding/kern.mjs:161`, `offboarding/scherm.js:146` |
