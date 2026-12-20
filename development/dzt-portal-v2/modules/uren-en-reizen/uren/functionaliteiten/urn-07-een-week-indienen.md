# URN-07 Een week indienen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker legt zijn week vast; het scherm stuurt de id's van de regels die het liet zien.
- **Stand in v1:** aan; geen flag in de code van de route (`uren.mjs:809-823`). Het venster in Command hoort bij het scherm `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.eigen` voor de eigen week; `uur.alle.schrijven` voor de week van een ander.
- **Schermen:** Command (`indienVenster`, `app.js:1212-1227`); Uren-app (`urenapp/urenapp.js:567-572`).
- **Routes, functie of taak:** `POST /api/indienen` (`uren.mjs:809-823`).
- **Regels:** `week` is een maandag (`uren.mjs:112`). De week wordt voor de transactie vastgezet (`weekSlot`, `uren.mjs:33-38`). Een ingediende of goedgekeurde week geeft 409 (`uren.mjs:813`). De meegestuurde id's moeten precies de regels van die week zijn zonder correctieregels, anders 409 (`uren.mjs:814-815`, `uren.mjs:118-119`). De status, de regels, het totaal en wie indiende gaan in `uur_week`; een eerdere beoordeling en reden worden gewist (`uren.mjs:817-820`). Audit `week.ingediend` (`uren.mjs:821`). De Uren-app biedt indienen pas aan als er regels staan en weigert zolang er nog een uur van die week op het toestel wacht (`urenapp/urenapp.js:624-625`, `urenapp/urenapp.js:568`); Command laat een lege week indienen (`app.js:1225`).
- **Gegevens:** schrijft `uur_week`; leest `uur`.
- **Toets:** `toets.mjs:453` (UREN-001, DATA-003).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/indienen'`, `weekInvoer`, `regelsVan`, `indienVenster` | `uren.mjs:809`, `uren.mjs:111`, `uren.mjs:118`, `app.js:1212` |
