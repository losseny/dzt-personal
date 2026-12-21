# NOT-11 Synchronisatie en de offline kopie in Command

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Command houdt een volledige kopie van de zichtbare notities op het toestel bij met `GET /api/notities?sinds=`, ook van verwijderingen. Zonder verbinding leest en zoekt de gebruiker in die kopie; nieuwe notities, wijzigingen, weghalen, antwoorden, eigen vragen en dossierinvoer gaan in een wachtrij.
- **Stand in v1:** aan in Command op `app.dztechnologies.dev`. Op het portaal is er geen kopie (`portaal/portaal.js:2212-2214`) en Command op het portaal bewaart volgens het commentaar niets in de browser (`app.js:109-111`).
- **Wie:** `notitie.schrijven`.
- **Schermen:** geen eigen scherm; de teller van de wachtrij en de stand van het net in Command (`app.js:6436`). Een notitie uit de wachtrij heeft een negatief id; na het versturen vervangt het scherm het adres door het echte id (`app.js:6407-6408`).
- **Routes, functie of taak:** `GET /api/notities?sinds=<ISO>` (`notities.mjs:96-99`); de synchronisatie in Command (`app.js:6393-6403`); `notitiesLokaal` (`app.js:5256-5271`); de wachtrij `WACHTBAAR` (`app.js:5096-5098`), `wachtrijItem` (`app.js:5190-5204`), `metWachtrij` (`app.js:5207-5239`), `metWachtendeVragen` (`app.js:5242-5248`); vooraf klaarzetten voor Voorbereiden (`app.js:5320-5329`).
- **Regels:** `sinds` moet een tijdstip zijn, anders 400 (`notities.mjs:93`). Met `sinds` komen alle zichtbare notities met `gewijzigd_op` later dan `sinds`, met volledige tekst en ook verwijderde (`notities.mjs:97`). Het toestel bewaart `nu` uit het antwoord als volgende `sinds` (`app.js:6400`). De kopie telt 14 dagen na de laatste keer bijwerken (`app.js:5147-5148`, `app.js:5258`). In de wachtrij: `POST /api/notities`, `PUT` en `DELETE /api/notities/:id`, `POST /api/notities/:id/vragen`, `POST /api/notities/:id/dossier`, `POST /api/dossier/:id` (`app.js:5096-5098`). Meerdere wijzigingen op dezelfde notitie worden samengevoegd met de versie waarop de gebruiker begon (`app.js:5176-5179`). Een fout 5xx of 429 wordt hooguit vier keer opnieuw geprobeerd, daarna komt de opdracht bij Mislukt (`app.js:6385-6387`). Klaarzetten: voor hooguit acht klanten van de nieuwste notities met een klant de voorbereiding, het profiel en de briefing; daarnaast hooguit 30 notities (`app.js:5325-5328`).
- **Gegevens:** leest `notitie`; op het toestel IndexedDB met de winkels `notities`, `cache` en `wachtrij` (`app.js:5106`).
- **Toets:** `toets.mjs:2290` (kop: "offline-klaar"); de wachtrij in de browser niet gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `?sinds=` in `'GET /api/notities'` | `notities.mjs:96` |
| `WACHTBAAR`, `zonderServer`, `inWachtrij`, `wachtrijItem`, `metWachtrij`, `notitiesLokaal` | `app.js:5096`, `app.js:5156`, `app.js:5173`, `app.js:5190`, `app.js:5207`, `app.js:5256` |
| de synchronisatie met `meta:notities_sinds` | `app.js:6393` |
