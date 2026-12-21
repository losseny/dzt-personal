# CMD-35 Het weekbericht en de bundel

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op maandagochtend (of via de bundel) drie regels bovenaan de momentkaart: wat deze week bijzonder is per dag, wat stil ligt
  (klantzaken, deals, tickets) en een denkvraag. Een bundel uit een pushmelding opent het startscherm op een vast moment.
- **Stand in v1:** aan.
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de momentkaart.
- **Routes, functie of taak:** het weekbericht in `opening` (`jedag.js:396-399`, `jedag.js:653-665`); `bundelMoment` en `BUNDEL`
  (`jedag.js:794-798`); `st.bundel` uit het adres (`app.js:7310-7313`, `app.js:7585`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-62](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-62-de-opening-per-moment.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Maandagochtend: moment ochtend of na het sporten, of de gewone stand tussen 08:00 en 10:30 buiten een afspraak (`jedag.js:396-399`).
  - Een bundel (`ochtend`, `week`, `middag`, `afsluiten`) wint die dag van de gewone stand, niet van gym, privé, onderweg, werkblok,
    reis, pauze, vrij of avond (`jedag.js:794-798`); hij geldt een half uur (`app.js:7313`).
  - Met het weekbericht staat Stil niet nog eens los (`jedag.js:385-393`).
  - Een reisdag in de week maakt het bericht privé (`jedag.js:663`).
- **Gegevens:** alleen in het geheugen (`st.bundel`).
- **Toets:** `vandaag/toets-moment.mjs` `[onbekend]` welke blokken precies.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Weekbericht | `jedag.js:653-665` |
| `BUNDEL`, `bundelMoment` | `jedag.js:796-798` |
