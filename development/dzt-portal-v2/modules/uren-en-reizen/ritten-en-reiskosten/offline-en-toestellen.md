# Ritten en reiskosten: offline en toestellen

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Deze module heeft geen eigen offline-mechanisme. Ze gebruikt dat van Command; de Uren-app laat een rit alleen wachten als deel van een stuk (module Uren, URN-41).

## Command

- **Wat op het toestel staat:** de ritten van de eigen weken die Command vooraf laadt; met `rit.overzicht` ook het maandoverzicht van deze maand, de km-tarieven en het doorbelastingstarief (`app.js:5282`, `app.js:5286`). De opslag is IndexedDB per gebruiker (`app.js:5083`).
- **De wachtrij:** `POST /api/ritten` en `PUT` en `DELETE /api/ritten/:id` mogen zonder verbinding wachten (`app.js:5096`). De lijst `GET /api/ritten` toont wachtende nieuwe ritten met een negatief id en wachtende wijzigingen over de serverkopie heen (`app.js:5222`, `app.js:5230`). De wachtrij noemt ze "rit" (`app.js:6436`).
- **Wat niet wacht:** het koppelen van parkeerbonnen (`app.js:1863-1866`) en het km-voorbeeld (`app.js:5332`).
- **Bij een botsing:** de server vergelijkt `row_version` bij `PUT` (`ritten.mjs:224`); een wachtende nieuwe rit krijgt 409 als er voor dat agendapunt of die dag al een rit staat (`ritten.mjs:177`) of als de week intussen dicht is, ook 409 (`uren.mjs:39-44`). Wat Command dan met de wachtrij doet, is het mechanisme van Command (module Uren, URN-42) en is hier niet opnieuw gelezen `[onbekend]`.
- **Doorsturen:** Command stuurt naar het portaal niet door zolang er iets in de wachtrij van dat toestel staat (`app.js:138`).

## Reiskosten

- Niets van de reiskosten per project staat offline op een toestel: `CLAUDE.md:3330` zegt het en `werk/offline.js` noemt `projectreiskosten` nergens (gezocht, niet gelezen).
