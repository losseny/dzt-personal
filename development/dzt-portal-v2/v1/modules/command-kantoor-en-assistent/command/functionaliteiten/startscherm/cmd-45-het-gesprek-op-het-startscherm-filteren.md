# CMD-45 Het gesprek op het startscherm filteren

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het gesprek onder het startscherm staat een open voorstel van de Secretaris of een collega alleen als zijn zaak urgent is;
  een antwoord op een eigen vraag blijft altijd staan.
- **Stand in v1:** uit beeld: het vrije gesprek is weg (`GEEN_CHAT`, `app.js:78-84`); het gesprek met kaarten die op een Ja wachten
  blijft volgens het commentaar bestaan (`app.js:80-81`) `[onbekend]` of die kaarten op het startscherm nog verschijnen.
- **Wie:** de eigenaar.
- **Schermen:** het gesprek op `#vandaag` (`praatBlok`, module assistent-en-gesprek).
- **Routes, functie of taak:** `zaakVan`, `nietNu` (`jedag.js:165-169`); gebruikt in `praatBlok` (`app.js:6683-6688`); `urgent` op het
  startscherm (`app.js:7601-7605`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-61](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-61-voorstellen-uit-open-voor-het-startscherm.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:** de zaak is `over`, anders het gesprek van een conceptvoorstel, anders de rij (`jedag.js:168`); bij een strikt moment alleen
  wat echt urgent is (`app.js:7600-7604`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:1300-1303` (`nietNu`).
- **Zekerheid:** `[gecontroleerd]` voor `jedag.js`; het gesprek zelf is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zaakVan`, `nietNu` | `jedag.js:168-169` |
| Gebruik | `app.js:6683-6688`, `app.js:7601-7605` |
