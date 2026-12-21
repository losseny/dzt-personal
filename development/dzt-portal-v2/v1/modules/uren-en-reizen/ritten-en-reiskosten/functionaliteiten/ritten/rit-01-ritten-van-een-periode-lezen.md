# RIT-01 Ritten van een periode lezen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker leest zijn eigen ritten van een periode. Met `rit.overzicht` leest iemand ook de ritten van een ander. Bij elke rit rekent de server het bedrag van de km-vergoeding en geeft hij de gekoppelde parkeerbonnen mee. Daarnaast komen de eerdere bestemmingen (snelkeuze) en het laatst gebruikte vervoer mee.
- **Stand in v1:** aan; geen flag in de route (`ritten.mjs:181-200`).
- **Wie:** `rit.eigen` voor de eigen ritten, `rit.overzicht` voor die van een ander (`ritten.mjs:170`, `ritten.mjs:185`).
- **Schermen:** Command, de week in Mijn uren (`app.js:671`, zie RIT-05); de Uren-app (`urenapp/urenapp.js:288`, `urenapp/urenapp.js:753`; module Uren); Ritten nalopen leest het niet. Ook de offline kopie van Command haalt het op (`app.js:5282`).
- **Routes, functie of taak:** `GET /api/ritten?van=&tot=&gebruiker=` (`ritten.mjs:181`).
- **Regels:**
  - `van` en `tot` zijn datums met `van` niet na `tot` (`ritten.mjs:183`); de periode is hooguit 400 dagen (`ritten.mjs:184`).
  - Zonder `gebruiker` gaat het om de aanvrager (`ritten.mjs:182`).
  - `km_bedrag_cent` = km in hectometers maal het tarief van die dag voor dat vervoer, afgerond op hele centen; zonder tarief leeg (`ritten.mjs:193`, `ritten.mjs:51`, `ritten.mjs:144`). Het tarief zelf gaat niet mee in het antwoord (`ritten.mjs:186`, `ritten.mjs:193`).
  - `parkeren`: de declaraties die naar de rit wijzen, met bedrag, betaalwijze en of er een bon is (`ritten.mjs:190-191`).
  - `vorige`: per bestemming (hoofdletters gelijk) de laatste rit met km, alleen ritten zonder soort reis of met `retour`, de laatst gebruikte eerst (`ritten.mjs:194-197`).
  - `laatste`: vervoer en betaalwijze van de laatste rit die geen `geen` en geen `vliegtuig` is (`ritten.mjs:198`).
  - De kolommen `reis` en `doel` komen mee (`ritten.mjs:189`).
- **Gegevens:** leest `rit`, `rit_tarief`, `declaratie`.
- **Toets:** `toets.mjs:2067-2071` (eigen ritten, vorige, laatste; een medewerker ziet geen ritten van een ander, een manager wel); `toets.mjs:1391` (vliegtuig wordt niet het laatste vervoer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ritten'`, `eigenOfOverzicht`, `TARIEF_OP`, `kmBedrag` | `ritten.mjs:181`, `ritten.mjs:170`, `ritten.mjs:144`, `ritten.mjs:51` |
