# NOT-14 Vragen bij een notitie beantwoorden of zelf toevoegen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een notitie staan open vragen. De gebruiker vult een antwoord in (bewaard bij het verlaten van het veld) of zet zelf een vraag erbij. Een antwoord markeert de notitie zodat een ronde hem opnieuw leest.
- **Stand in v1:** aan (`notities.mjs:130-148`). Vragen met bron `ai` maakt alleen de AI-check (`notitie-ai.mjs:109`), die de server niet aanroept (zie [NOT-17](not-17-de-ai-check-vragen-en-todos.md)); vragen met bron `voorbereiding` komen uit de module Vandaag en dag (`dag/routes.mjs:49`).
- **Wie:** `notitie.schrijven` en de notitie moet zichtbaar zijn (`notities.mjs:131-132`).
- **Schermen:** Command, kaart Vragen met teller en voortgangsbalk (`notitieVragenKaart`, `app.js:2287-2324`), ook in Voorbereiden (`app.js:2521`); portaal (`vragenBlok`, `portaal/portaal.js:2341-2358`). Zonder vragen zegt het scherm dat de AI twee minuten na het typen kijkt "of er nog iets onduidelijk is" en de vragen daar zet (`app.js:2318`).
- **Routes, functie of taak:** `POST /api/notities/:id/vragen` (`notities.mjs:130-148`).
- **Regels:** zonder `vraag_id` is `vraag` 3 tot 500 tekens en wordt een nieuwe vraag met bron `zelf` (`notities.mjs:136-139`). Een antwoord is hooguit 5000 tekens; leeg maakt het antwoord leeg (`notities.mjs:134`, `notities.mjs:140-144`). Een onbekende of weggehaalde vraag geeft 404 (`notities.mjs:143`). Altijd `vragen_op = now()` op de notitie (`notities.mjs:145`). Audit `notitie.vraag` met `vraag_id` en of er een antwoord was (`notities.mjs:146`). Offline gaat het verzoek in de wachtrij (`app.js:5097`).
- **Gegevens:** schrijft `notitie_vraag`, `notitie` (`vragen_op`); `audit_event`.
- **Toets:** `toets.mjs:2330` (dynamische notities).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notities/:id/vragen'`, `vragenVan` | `notities.mjs:130`, `notities.mjs:67` |
| `notitieVragenKaart`, `vragenBlok` | `app.js:2287`, `portaal/portaal.js:2341` |
