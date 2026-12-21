# RIT-14 Het maandoverzicht Ritten en bonnen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per maand en per medewerker: het aantal ritten en bonnen, het vervoer, de km, de km-vergoeding, de kosten per betaalwijze en wat te vergoeden is. Daaronder de dagen met uren zonder reisantwoord, alle ritten en alle bonnen; voor wie dat mag ook de blokken Bonnen: akkoord, Amex en de export.
- **Stand in v1:** aan; geen flag (`ritten.mjs:255-310`).
- **Wie:** `rit.overzicht` (`ritten.mjs:256`). Het Amex-deel alleen voor de eigenaar (`ritten.mjs:169`, `ritten.mjs:296`); de knop Corrigeer alleen met `uur.goedkeuren`, bij een ander en niet geëxporteerd (`ritten/schermen.js:110`).
- **Schermen:** Uren-app `#ritten` (`urenapp/urenapp.js:1629`, `urenapp/urenapp.js:1653`, `urenapp/urenapp.js:1712`); Command `#ritten`, doorgestuurd naar `/urenapp#ritten` (`app.js:121`); het menu van het portaal (`dzt-schil.js:683`). Het scherm: `toonRitten` (`ritten/schermen.js:103-147`).
- **Routes, functie of taak:** `GET /api/rittenoverzicht?maand=JJJJ-MM` (`ritten.mjs:255`); het scherm haalt daarnaast `GET /api/ritexport` (RIT-19) en `GET /api/bonakkoord` (module Declaraties) op (`ritten/schermen.js:107-108`).
- **Regels:**
  - `maand` in de vorm JJJJ-MM (`ritten.mjs:258`); de maand is de kalendermaand (`ritten.mjs:263`).
  - Per rit: km-vergoeding = km maal het tarief van die dag, per rit afgerond (`ritten.mjs:287-288`). Km zonder tarief tellen als "zonder tarief" bij `eigen_auto`, `zaak_auto` en `anders` (`ritten.mjs:289`).
  - Kosten per betaalwijze van ritten en bonnen samen; privé voorgeschoten telt als te vergoeden; een afgewezen privébon telt niet mee (`ritten.mjs:276-281`, `ritten.mjs:291`).
  - Te vergoeden = privé voorgeschoten plus km-vergoeding (`ritten.mjs:294-295`).
  - Bonnen: alleen declaraties die geen concept zijn (`ritten.mjs:273`).
  - Nog niet ingevuld: dagen in die maand met uren (meer dan 0 minuten) en zonder rit, vanaf de datum van de eerste rit in het portaal (`ritten.mjs:264-269`).
  - Amex (alleen eigenaar): de datum van de laatste afschrijving, de afschrijvingen van die maand met een positief bedrag zonder rit of bon (met een markering reisachtig) en de ritten en bonnen "betaald met Amex" zonder afschrijving vanaf tien dagen voor de maand (`ritten.mjs:296-308`).
  - Op het scherm: een maandkeuze; een kaart per medewerker; een tabel Alle antwoorden met de Amex-stand (gevonden, niet gevonden); een tabel Bonnen met een link naar de bon; een link naar Instellingen › Tarieven met `tarief.lezen` (`ritten/schermen.js:111-146`). Het Amex-blok staat niet op het oude urenadres (`urenapp/urenapp.js:1628`).
- **Gegevens:** leest `rit`, `rit_tarief`, `gebruiker`, `project`, `amex_transactie`, `declaratie`, `uur`.
- **Toets:** `toets.mjs:2089-2098` (403 voor een medewerker, de som per medewerker, 400 bij een verkeerde maand); `toets.mjs:2137-2141` (Amex alleen voor de eigenaar).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/rittenoverzicht'`, `nieuwM`, `amexMag`, `toonRitten`, `kaart` | `ritten.mjs:255`, `ritten.mjs:275`, `ritten.mjs:169`, `ritten/schermen.js:103`, `ritten/schermen.js:113` |
