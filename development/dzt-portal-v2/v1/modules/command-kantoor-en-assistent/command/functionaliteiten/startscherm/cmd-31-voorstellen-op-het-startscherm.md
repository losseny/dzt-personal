# CMD-31 Voorstellen op het startscherm

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de rijen van Open kiest het startscherm wat het als kaart voorlegt: alleen wat urgent is (rang 0, een zaak of een nieuw
  ticket), hooguit zoveel als het moment toelaat, met per kaart hooguit drie knoppen. Een nieuwe urgente zaak verschijnt als "Net binnen".
- **Stand in v1:** aan.
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de kaarten op `#vandaag` (`kaart`, `app.js:7366-7380`).
- **Routes, functie of taak:** `jeDag.voorstellen` (`jedag.js:143-154`), `jeDag.kaart` (`jedag.js:115-138`); `vulAan` (`app.js:7512-7533`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-61](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-61-voorstellen-uit-open-voor-het-startscherm.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Nooit privé (`jedag.js:144`).
  - Volgorde: Ter info (alleen in Cc) achteraan, dan de punten van de server (`prio`), oud achteraan, dan echt urgent (`jedag.js:145-148`).
  - Hoeveel: `op.max` uit de opening per moment, anders drie (`app.js:7526`, `jedag.js:185`). Bij een strikt moment alleen wat echt urgent
    is plus wat bij de afspraak van nu hoort (`jedag.js:150-152`, `app.js:7528-7529`).
  - Wordt het moment rustiger, dan gaan de nieuwste kaarten zonder handeling uit beeld (`app.js:7527-7528`).
  - Net binnen: alleen na de eerste tekening, hooguit eens per 10 minuten, niet in de rust (17:30 tot 07:00 of `data-rust`) tenzij echt
    urgent (`app.js:7350`, `app.js:7515-7523`, `jedag.js:153`).
  - Wat vandaag is afgehandeld of gelaten, komt die dag niet terug (`weg` in `dzt-home-<dag>`, `app.js:7355`).
  - Knoppen per soort: een mail Concept klaarzetten of Open concept, Herinner me, Al opgepakt (bij Cc: Gezien, Herinner me, Toch zelf
    reageren); een ticket de werkwoorden van de rij; een andere zaak de veeg, Naar een collega en Later (`jedag.js:115-138`).
  - Een reismail gaat nooit naar het conceptmodel: Open mail (`jedag.js:121-122`).
  - Naar een collega alleen als de server een kandidaat gaf, nooit bij een vraag van het team, een reis of privé; de namen staan vast in
    de code (`jedag.js:97-105`, `jedag.js:117-118`; namen niet overgenomen).
  - Bij een concept toont de kaart de eerste regel ervan (`app.js:7357-7365`).
- **Gegevens:** `localStorage` `dzt-home-<dag>`.
- **Toets:** `vandaag/toets.mjs:1000` en verder (`jeDag.voorstellen`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `VRAAG`, `NAAM`, `naarKnop`, `kaart`, `voorstellen` | `jedag.js:96-154` |
| `kaart`, `vulAan` op het scherm | `app.js:7366-7380`, `app.js:7512-7533` |
