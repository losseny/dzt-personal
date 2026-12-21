# URN-42 Offline in Command: uren in de wachtrij

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm Uren in Command werkt met een lokale kopie; een nieuw, gewijzigd of gewist uur wacht in een wachtrij en staat in de lijst als wachtend.
- **Stand in v1:** aan op `app.dztechnologies.dev`: geen flag in de gelezen regels (`app.js:5096`). Op het portaal bewaart Command niets op het toestel (`app.js:5135`) en is het scherm `#uren` doorgestuurd naar `/urenapp` (`app.js:121`, `app.js:389-390`). `app.dztechnologies.dev` stuurt alleen door met verbinding en een lege wachtrij (`app.js:136-138`). `[gecontroleerd]` voor de gelezen regels.
- **Wie:** de ingelogde gebruiker van Command.
- **Schermen:** Command, geen eigen scherm: de offline-laag van Command (`app.js:5082-5314`), met `WACHTBAAR` (`app.js:5096`) en `KLAARZETTEN` (`app.js:5277`).
- **Routes, functie of taak:** `POST /api/uren`, `PUT /api/uren/:id` en `DELETE /api/uren/:id` mogen wachten (`app.js:5096`); al het andere van Uren geeft zonder verbinding een melding (`app.js:5170`).
- **Regels:** een nieuw wachtend uur krijgt een negatief id en `wachtend: true` (`app.js:5186`, `app.js:5225-5229`); meerdere wijzigingen op één uur worden samengevoegd op de versie waarop begonnen is (`app.js:5175-5178`); wijzigen en daarna wissen wordt alleen wissen (`app.js:5180-5182`); een wachtende regel is niet aan te klikken (`app.js:692`). De app haalt vooraf de uren en weken van deze week en de drie weken ervoor op (`app.js:5277-5282`). Een kopie telt 14 dagen (`app.js:5147-5148`).
- **Gegevens:** IndexedDB op het toestel (naam niet in de gelezen regels).
- **Toets:** geen toets gevonden in de gelezen delen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels; het versturen van de wachtrij van Command is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `WACHTBAAR`, `zonderServer`, `inWachtrij`, `metWachtrij`, `KLAARZETTEN` | `app.js:5096`, `app.js:5156`, `app.js:5173`, `app.js:5207`, `app.js:5277` |
