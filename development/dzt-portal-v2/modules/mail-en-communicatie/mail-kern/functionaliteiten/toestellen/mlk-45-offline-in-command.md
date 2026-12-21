# MLK-45 Offline in Command

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Command haalt mail vooraf op (de eerste pagina van zes mappen, de gesprekken daarin, de concepten, de werklijst, relaties en relatiebeelden). Zonder verbinding kan de gebruiker lezen, Klaar of Heropen kiezen, een bak kiezen en op de werklijst Akkoord, Niet nodig of Bewaar notitie; die klikken staan in de wachtrij en worden meteen in de lijsten getoond.
- **Stand in v1:** aan, alleen met `mail.gebruiken` (`app.js:5343`, `app.js:6360`). `[gecontroleerd]`.
- **Wie:** wie `mail.gebruiken` heeft; Bewaar in de wachtrij alleen met `notitie.schrijven` (`app.js:6344`).
- **Schermen:** Command (`app.js:5334-5375`, `app.js:6342-6369`).
- **Routes, functie of taak:** `WACHTBAAR` voor `POST /api/v1/threads/:id/(done|folder)` en `POST /api/v1/werkitems/:id` met `akkoord`, `niet_nodig` of `bewaar` (`app.js:5340`, `app.js:6344`, `app.js:5403`); `KLAARZETTEN` (`app.js:5342-5354`, `app.js:6359-6369`); `OVERLAY` (`app.js:5361-5375`, `app.js:6346-6357`).
- **Regels:** vooraf hooguit 25 gesprekken per map, 80 gesprekken en 20 concepten (`app.js:5348`, `app.js:5351-5353`); uit de werklijst hooguit 20 relatiebeelden, 40 gesprekken en 20 concepten (`app.js:6365-6368`). De wachtrij gaat met de versie die de gebruiker zag; kwam er intussen nieuwe mail, dan weigert de server en staat het bij "niet verwerkt" (`app.js:5335-5338`). Offline lezen markeert niets als gelezen (`app.js:5337`). Een nieuw concept, uren boeken of een AI-concept kan alleen met verbinding (`app.js:5339`). Per gesprek telt de laatste bakkeuze in de wachtrij (`app.js:6348-6351`).
- **Gegevens:** op het toestel; zie [offline-en-toestellen](../../offline-en-toestellen.md).
- **Toets:** geen toets van dit deel gevonden in `mail/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`. De wachtrij zelf (`synchroniseer`, `metWachtrij`) is gedeeld met andere modules en niet helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `MAIL_VOORAF`, `MAIL_HOORT`, de mailregels in `WACHTBAAR`, `KLAARZETTEN`, `OVERLAY` | `app.js:5341`, `app.js:5356`, `app.js:5340`, `app.js:5342`, `app.js:5361` |
| `WERK_OFFLINE` en de werklijstregels | `app.js:5403`, `app.js:6344` |
