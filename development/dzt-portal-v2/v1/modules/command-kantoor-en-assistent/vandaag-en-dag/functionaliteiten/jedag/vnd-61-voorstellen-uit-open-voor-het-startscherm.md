# VND-61 Voorstellen uit Open voor het startscherm

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de rijen van Open kiest de browser welke zaken Chief op het startscherm voorstelt en met welke knoppen. Daarbij horen de dagen van Herinner me, de groet zonder groot getal en de keuze welk voorstel in het gesprek onder het startscherm mag staan. Het tekenen en het afhandelen doet het startscherm van Command ([CMD-31](../../../command/functionaliteiten/startscherm/cmd-31-voorstellen-op-het-startscherm.md), [CMD-32](../../../command/functionaliteiten/startscherm/cmd-32-een-voorstel-afhandelen.md)); de rijen bouwt `GET /api/open` ([VND-01](../open/vnd-01-de-lijst-open-opbouwen-op-de-server.md)).
- **Stand in v1:** aan; puur, zonder model (`jedag.js:78-95`). `[gecontroleerd]`
- **Wie:** wie het startscherm `#vandaag` of Je dag `#dagbeeld` opent; de rijen van Open krijgt alleen de eigenaar (`vandaag/open.mjs:640`).
- **Schermen:** het startscherm `#vandaag` (`app.js:7514`, `app.js:7554`, `app.js:7560`, `app.js:7603`, `app.js:7610`), Je dag `#dagbeeld` (`app.js:3655`, `app.js:3785`), Herinner me (`app.js:7009`), het gesprek onder het startscherm (`app.js:6683-6688`).
- **Routes, functie of taak:** `voorstellen` (`jedag.js:143-154`), `kaart` (`jedag.js:115-138`), `naarKnop` (`jedag.js:102-105`), `herinnerDagen` (`jedag.js:156-163`), `zaakVan` en `nietNu` (`jedag.js:165-169`), `briefing` (`jedag.js:171-174`); geen eigen route.
- **Regels:**
  - Nooit privé (`jedag.js:144`). Alleen rijen met rang 0 en de soort `zaak` of `linear` (`jedag.js:147`).
  - Volgorde: Ter info (alleen in Cc) achteraan, dan de meeste punten van de server (`prio`), oud achteraan, dan echt urgent vooraan (`jedag.js:145-148`).
  - Wat vandaag is afgehandeld of gelaten (`weg`) en wat al in beeld staat (`getoond`) valt weg; hooguit `max` voorstellen (`jedag.js:149`, `jedag.js:152`).
  - Met `echt` alleen wat echt urgent is of bij de afspraak van nu hoort; rijen die bij de afspraak horen maar niet rang 0 zijn, komen erbij met het label "Bij deze afspraak" (`jedag.js:139-143`, `jedag.js:150`, `jedag.js:152`).
  - `urgent` is het aantal, `ids` de zaken; `nieuw` ("Net binnen") is de eerste urgente zaak die bij de vorige peiling nog niet gezien was en niet in beeld staat; bij de eerste tekening nooit (`jedag.js:91-94`, `jedag.js:151-153`).
  - Een mail heeft drie keuzes: Concept klaarzetten (of Open concept als er een is), Herinner me en Al opgepakt (`jedag.js:106-114`, `jedag.js:120-122`, `jedag.js:128`). Een reismail gaat nooit naar het conceptmodel: Open mail (`jedag.js:121-122`). Al opgepakt staat vooraan als er een afspraak over de mail staat (`jedag.js:123-124`).
  - Ter info (alleen in Cc): Gezien, Herinner me en Open concept of Toch zelf reageren (`jedag.js:125-127`).
  - Een ticket uit Linear: de werkwoorden van de rij, hooguit drie; Laat is de veeg (`jedag.js:127`).
  - Een andere zaak: de veeg en Naar een collega (samen hooguit twee) en altijd Later (`jedag.js:119`, `jedag.js:129`).
  - Naar een collega: alleen de eerste kandidaat van de server, alleen als die naam in een vaste lijst staat; nooit bij een vraag van het team, een reis of privé; alleen met een gesprek, todo of stap (`jedag.js:97-105`, `jedag.js:117-118`). Bij drie namen geeft de knop een voorstel in het gesprek in plaats van een directe Ja (`jedag.js:99-101`, `jedag.js:104`). De namen staan hard in de code (`jedag.js:101`; namen niet overgenomen). Bij een mail staat Naar als kleine regel onder de knoppen (`jedag.js:113`, `jedag.js:130`); de reden van de server staat erbij (`jedag.js:133-134`).
  - Het label: Nieuw van een klant, Je vroeg dit terug, Ter info (met aan wie de vraag is), Urgent, Vraag van het team of Nu (`jedag.js:135`). De zin: de zin of stand van de server, de reden en de vraag van de knoppen (`jedag.js:132`, `jedag.js:136`).
  - Herinner me: Morgen (alleen als morgen een werkdag is), Maandag en Volgende week (dezelfde dag, op een werkdag), elk één keer, met de datum (`jedag.js:156-163`).
  - Het gesprek: een open voorstel dat de gebruiker niet zelf vroeg, staat er alleen als zijn zaak urgent is; een antwoord op een eigen bericht blijft (`jedag.js:165-169`). De zaak is `over`, anders het gesprek van een conceptvoorstel, anders de rij (`jedag.js:168`). Het eigen bericht wordt herkend aan een vaste afzendernaam (`jedag.js:169`; naam niet overgenomen).
  - De groet: "Eén ding vraagt je nu; de rest loopt." tot tien in woorden, daarboven een getal; zonder urgent "Niets urgents. De rest loopt." (`jedag.js:171-174`).
- **Gegevens:** geen; de velden van de rijen komen uit `GET /api/open` (`vandaag/open.mjs:299-339`).
- **Toets:** `vandaag/toets.mjs:1000-1078` (het startscherm), `vandaag/toets.mjs:1284-1292` (`briefing`), `vandaag/toets.mjs:1293-1312` (`nietNu`), `vandaag/toets.mjs:1525-1580` (de volgorde op punten), `vandaag/toets-moment.mjs:353-365` (de drie keuzes op een mail en `herinnerDagen`; draait mee met `vandaag/toets.mjs:1583`).
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VRAAG`, `NAAM`, `naarKnop`, `kaart`, `voorstellen` | `jedag.js:96-154` |
| `plus`, `wdag`, `opWerkdag`, `herinnerDagen` | `jedag.js:157-163` |
| `zaakVan`, `nietNu`, `TAL`, `briefing` | `jedag.js:168-174` |
