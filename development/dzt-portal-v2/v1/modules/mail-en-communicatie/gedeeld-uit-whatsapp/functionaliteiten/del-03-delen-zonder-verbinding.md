# DEL-03 Delen zonder verbinding: de wachtrij van Werk

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** deelt de eigenaar vanaf Android terwijl er geen verbinding is, dan gaat het bericht in de wachtrij van de Werk-app en wordt het later verstuurd, met de tijd van delen.
- **Stand in v1:** aan voor `POST /api/gedeeld`; de wachtrij zelf hoort bij de Werk-app (`werk/offline.js:29-37`). Of de wachtrij in de app alleen werkt met een schakelaar aan, is hier niet nagegaan `[onbekend]`.
- **Wie:** de eigenaar; de wachtrij onthoudt voor welk account het verzoek is (`werk/offline.js:284`, `werk/offline.js:315`, `server.mjs:1142-1145`).
- **Schermen:** de Werk-app; wat wacht staat op `#uitbak` (Wacht op verbinding) met het label `Gedeeld` (`werk/scherm.js:151-154`).
- **Routes, functie of taak:** `POST /api/gedeeld` (`deel/routes.mjs:98-106`); `soortVan` (`werk/offline.js:29-37`); `inRij` (`werk/offline.js:283-311`); de start zonder verbinding (`werk/scherm.js:5044-5047`).
- **Regels:**
  - `soortVan('POST', '/api/gedeeld')` geeft `gedeeld`: dit verzoek mag wachten (`werk/offline.js:34`). Maak ticket, Weg en Opnieuw niet: alleen met verbinding (`werk/toets-offline.mjs:20`).
  - In de wachtrij staat het lichaam met als omschrijving `Gedeeld: ` en de eerste 80 tekens van de tekst (`werk/offline.js:308`).
  - De lijst `GET /api/gedeeld` wordt niet op het toestel bewaard (`werk/offline.js:42`, `werk/toets-offline.mjs:28`).
  - Bij het versturen gaat de tijd van schrijven mee in de kop `x-dzt-geschreven` (`werk/offline.js:315`). De server neemt die alleen als hij tussen 14 dagen terug en nu ligt; een tijd in de toekomst wordt nu (`server.mjs:1121-1123`, `server.mjs:1623`). `POST /api/gedeeld` zet hem in `gemaakt` (`deel/routes.mjs:101-102`).
  - Start de app zonder verbinding, dan begint de wachtrij met het laatst bekende account en roept de app `ontvangDelen` aan; zonder bekend account blijft de tekst in het adres en staat er "Gedeeld bericht nog niet bewaard: open de app opnieuw met verbinding." (`werk/scherm.js:5044-5047`).
  - Staat het in de wachtrij, dan toont de app "Gedeeld; gaat mee zodra er verbinding is" (`werk/scherm.js:4981`).
- **Gegevens:** op het toestel de wachtrij van Werk (zie [offline-en-toestellen](../offline-en-toestellen.md)); op de server `deelbericht`.
- **Toets:** `werk/toets-offline.mjs:18`, `werk/toets-offline.mjs:20`, `werk/toets-offline.mjs:28`, `werk/toets-offline.mjs:134`, `werk/toets-offline.mjs:150`.
- **Zekerheid:** `[gecontroleerd]` voor de regels hierboven; de rest van de wachtrij (versturen, fouten, conflicten) is van de module `werk-scherm` en niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `soortVan` | `werk/offline.js:29` |
| `inRij` (tak `gedeeld`) | `werk/offline.js:308` |
| `geschrevenOp` | `server.mjs:1123` |
| De start zonder verbinding | `werk/scherm.js:5044` |
