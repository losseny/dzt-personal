# URN-37 Rapport in de Uren-app

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per persoon en periode de uren per dag en project, het aantal kantoor-, klant- en thuisdagen, de ritten en km, de km per klant en signalen; als bestand een CSV. Wie mag goedkeuren ziet hier ook de weken die wachten (URN-09).
- **Stand in v1:** aan; geen flag in de code van de route (`urenapp/routes.mjs:201-281`). Dit is het scherm waar Command `#beoordelen` en `#overzicht` naar doorsturen (`app.js:122`). `[gecontroleerd]`.
- **Wie:** iedereen zichzelf; met `uur.alle.lezen` iedereen of één persoon (`urenapp/routes.mjs:222-224`).
- **Schermen:** Uren-app, scherm Rapport (`toonRapport`, `urenapp/urenapp.js:1185-1250`); afdrukken via de browser (`urenapp/urenapp.js:1236`).
- **Routes, functie of taak:** `GET /api/urenrapport?van=&tot=&gebruiker=` en met `csv` (`urenapp/routes.mjs:201-281`).
- **Regels:** de periode is hooguit 370 dagen (`urenapp/routes.mjs:203`). De km-vergoeding komt alleen mee met `rit.overzicht` en alleen met een vastgelegd tarief (`urenapp/routes.mjs:228-231`, `urenapp/routes.mjs:249`). Signalen: een rit naar een klant zonder uren bij die klant op die dag (`urenapp/routes.mjs:251-253`), een afgelopen week onder de norm vanaf de eerste uren in de periode (`urenapp/routes.mjs:259-264`), een dag met uren zonder omschrijving (`urenapp/routes.mjs:265`). De lijst feedback komt alleen mee voor de eigenaar, hooguit 50 meldingen (`urenapp/routes.mjs:271-273`). De CSV heeft per persoon regels `uur`, `rit` en `totaal` (`urenapp/routes.mjs:276-280`).
- **Gegevens:** leest `uur`, `rit`, `gebruiker`, `project`, `klant`, `taak`, `rit_tarief`, `feedback`.
- **Toets:** `urenapp/toets.mjs:118`, `urenapp/toets.mjs:173`, `urenapp/toets.mjs:181`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/urenrapport'` (tak zonder project), `toonRapport` | `urenapp/routes.mjs:222`, `urenapp/urenapp.js:1185` |
