# Notities: offline en toestellen

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alleen Command op `app.dztechnologies.dev` heeft een offline kopie van notities. Het portaal en Command op het portaal bewaren niets in de browser (`portaal/portaal.js:2212-2214`, `app.js:109-111`).

**Wat er op het toestel staat (Command)**

- IndexedDB, winkel `notities`: alle zichtbare notities met volledige tekst, bijgehouden met `GET /api/notities?sinds=` (`app.js:5106`, `app.js:6393-6400`). De tijd van de laatste ronde staat onder `meta:notities_sinds` in de winkel `cache` (`app.js:6400`).
- IndexedDB, winkel `cache`: losse antwoorden zoals `/api/notities/:id` en `/api/voorbereiden/:id`, vooraf klaargezet voor hooguit acht klanten (`app.js:5320-5329`).
- IndexedDB, winkel `wachtrij`: verzoeken die wachten op verbinding (`app.js:5096-5098`, `app.js:5173-5187`).
- `localStorage`: de herstelkopie van een notitie in bewerking onder `dzt-notitie:<gebruiker>:<uuid>` (`app.js:2129`, `app.js:4423`).

**De wachtrij**

- Wachtbaar: nieuwe notitie, wijzigen, weghalen, een antwoord of eigen vraag, een dossierregel invullen, een besluit op een dossierregel (`app.js:5096-5098`). De foto, aanvullen, terugzetten en het todo-besluit kunnen alleen met verbinding (`app.js:5170`).
- Een nieuwe notitie in de wachtrij heeft een negatief id; lezen, wijzigen en weghalen werken op het item in de wachtrij (`app.js:5186`, `app.js:5190-5204`). Na versturen krijgt het scherm het echte id (`app.js:6388`, `app.js:6407-6408`).
- Meerdere wijzigingen op dezelfde notitie worden één verzoek met de versie waarop de gebruiker begon (`app.js:5176-5179`); wijzigen en dan weghalen wordt alleen weghalen (`app.js:5180-5183`).
- Lijsten en de notitie tonen wat nog wacht, met `wachtend: true` (`app.js:5224`, `app.js:5232-5237`, `app.js:5242-5254`).
- Een fout 5xx of 429 wordt hooguit vier keer opnieuw geprobeerd; een andere fout gaat naar `mislukt` (`app.js:6385-6387`).

**Bij een botsing**

- Een wachtende wijziging met een oude `row_version` krijgt bij het versturen 409 van de server (`notities.mjs:288`) en komt in `mislukt` (`app.js:6387`). Hoe het scherm `mislukt` toont, is niet gelezen `[onbekend]`.
- Op het scherm zelf: de keuze tussen hun versie en de eigen tekst als nieuwe notitie (zie [NOT-06](functionaliteiten/not-06-vanzelf-bewaren-herstelkopie-en-conflict.md)).

**Houdbaarheid**

- Een kopie telt 14 dagen na de laatste keer van de server; daarna geeft de app hem zonder verbinding niet meer (`app.js:5144-5148`, `app.js:5258`).
