# Declaraties: offline en toestellen

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Command

- **Wat op het toestel staat:** de antwoorden van `GET /api/declaraties` van de eigen bonnen van de laatste vier weken (`app.js:5279-5283`). Het bonbestand zit daar niet in (de route geeft het niet, `declaraties.mjs:79`).
- **De wachtrij:** `POST /api/declaraties` en `PUT` of `DELETE /api/declaraties/:id` mogen wachten (`app.js:5094-5096`). Een nieuwe bon met een bestand gaat met het bestand in de body de wachtrij in (`app.js:1934-1938`, `app.js:5231`).
- **Wat de gebruiker ziet:** een wachtende nieuwe bon staat in de lijst met een negatief id en is niet aan te klikken; een wachtende wijziging of verwijdering is al verwerkt in de lijst (`app.js:5223`, `app.js:5231`, `app.js:1904`). De wachtrij noemt het verzoek bon (`app.js:6436`).
- **Niet offline:** het koppelen van een parkeerbon aan een rit (`app.js:1863`), de correctie, Bonnen: akkoord en de opslag (niet in `WACHTBAAR`, `app.js:5095`).
- **Bij een botsing:** `PUT` stuurt de `row_version` mee die bij het openen gold (`app.js:1937`); de server geeft 409 als de bon intussen gewijzigd is (`declaraties.mjs:96`) of de week intussen is ingediend (`uren.mjs:41-43`). Wat de wachtrij daarna doet, hoort bij de module Command en is niet gelezen `[onbekend]`.
- **Doorsturen:** op `app.dztechnologies.dev` wordt niet naar het portaal doorgestuurd zolang er iets in de wachtrij van dit toestel staat (`app.js:138`).

## Uren-app

- Een bon gaat alleen met verbinding: hij wacht niet in de rij en staat niet in de kopie op het toestel (`urenapp/urenapp.js:213`, `urenapp/offline.js:25`).

## Tab Reiskosten in Werk

- Geen offline gedrag voor bonnen gevonden in `kostenBlad` (`werk/scherm.js:3908-3931`).
