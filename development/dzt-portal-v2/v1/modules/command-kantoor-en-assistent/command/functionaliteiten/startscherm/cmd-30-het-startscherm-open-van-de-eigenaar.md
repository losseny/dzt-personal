# CMD-30 Het startscherm Open van de eigenaar

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm `#vandaag` met de titel Open: de datum, chips (hoeveel urgent, Alles (N), de concepten), de momentkaart of een
  groet, hooguit een paar voorstellen als kaart en een blad met de hele lijst Open. Onderweg ligt de autostand eroverheen.
- **Stand in v1:** aan op app.; op het portaal doorgestuurd naar Home `/` (`app.js:117`). Het gesprek met Chief eronder is uit beeld
  (`GEEN_CHAT`, `app.js:84`); de snelle vragen ook (`app.js:7345`).
- **Wie:** het beginscherm van wie `cc.eigenaar` heeft ([CMD-05](../opbouw-en-navigatie/cmd-05-het-beginscherm-per-rol.md)); het
  Chief-paneel alleen voor `isEigenaar()` (`app.js:7342`).
- **Schermen:** `#vandaag` (`toonHome`, `app.js:7309-7633`); het blad opent de lijst van Open (`toonOpen`, module vandaag-en-dag,
  `app.js:7336`).
- **Routes, functie of taak:** `GET /api/open` en `GET /api/moment` (`app.js:7583`); per moment `GET /api/dag`, `/api/reis`,
  `/api/denktank`, `/api/fit` (`HOME_BRON`, `app.js:6978-6996`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-61](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-61-voorstellen-uit-open-voor-het-startscherm.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Eerst uit de lokale kopie van `/api/open`, alleen groet en chips, alleen als die van vandaag is en alles gelezen; de kaarten pas na de
    verse lezing (`app.js:7628-7632`).
  - Elke 60 s opnieuw zolang het scherm zichtbaar is en het blad dicht (`app.js:7627`).
  - Zonder moment de groet van voor 22 oktober 2026 met de volgende afspraak (`app.js:7571-7572`).
  - Wat niet gelezen is, staat erbij ("Niet gelezen: …"), behalve bij een strikt of privé moment en onderweg (`app.js:7561`,
    `app.js:7570`).
  - Wat Chief vandaag deed (concepten, taken, afgevinkt) staat in het blad (`app.js:7575-7577`).
  - De groet zegt hoeveel dingen nu vragen, in woorden tot tien, zonder groot getal (`jedag.js:171-174`).
  - Per dag een stand op het toestel (`dzt-home-<dag>`: weg, gezien, net, chat); een oude dag wordt opgeruimd (`app.js:6957-6966`).
  - `?bundel=…&dag=…` in het adres geldt een half uur ([CMD-35](cmd-35-het-weekbericht-en-de-bundel.md), `app.js:7313`).
  - Het getal Nu gaat naar het menu (`app.js:7547`).
- **Gegevens:** `localStorage` `dzt-home-<dag>`; IndexedDB-kopie van `/api/open`.
- **Toets:** `vandaag/toets.mjs:1000-1004` en verder (voorstellen); `vandaag/toets-moment.mjs:189-191` (de opening).
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels; de lijst Open zelf (`toonOpen`) hoort bij vandaag-en-dag en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `homeS`, `homeBewaar`, `HOME_BRON`, `laadBronnen` | `app.js:6957-6996` |
| `toonHome` | `app.js:7309-7633` |
| `kop`, `ververs` | `app.js:7552-7598` |
| `briefing` | `jedag.js:171-174` |
