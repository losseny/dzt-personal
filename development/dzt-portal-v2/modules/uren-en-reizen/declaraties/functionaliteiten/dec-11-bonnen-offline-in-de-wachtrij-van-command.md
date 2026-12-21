# DEC-11 Bonnen offline in de wachtrij van Command

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zonder verbinding kan een medewerker in Command een bon toevoegen, aanpassen of weghalen. Het verzoek wacht op het toestel en de lijst toont de bon alvast als wachtend.
- **Stand in v1:** aan; het scherm dat dit gebruikt (DEC-10) is op het portaal doorgestuurd.
- **Wie:** `decl.eigen`.
- **Schermen:** Mijn uren in Command; de wachtrij noemt zo'n verzoek bon (`app.js:6436`).
- **Routes, functie of taak:** `WACHTBAAR` (`app.js:5094-5096`); de lijst met wachtende bonnen (`app.js:5223`, `app.js:5231`); de kopie op het toestel (`app.js:5283`).
- **Regels:**
  - In de wachtrij mag `POST /api/declaraties` en `PUT` of `DELETE /api/declaraties/:id` (`app.js:5095`).
  - Een wachtende nieuwe bon krijgt een negatief id en `row_version` 0; het bestand blijft uit de lijst, alleen `heeft_bon` (`app.js:5231`).
  - Een wachtende wijziging of verwijdering wordt over de geladen lijst gelegd (`app.js:5223`).
  - Van de laatste vier weken worden de eigen bonnen op het toestel bewaard (`app.js:5279-5283`).
  - Het koppelen van een parkeerbon (DEC-06) gaat alleen met verbinding (`app.js:1863`).
  - De Uren-app doet dit niet: daar wacht een bon niet in de rij (`urenapp/urenapp.js:213`).
- **Gegevens:** de wachtrij en de kopie in de database op het toestel; zie [offline en toestellen](../offline-en-toestellen.md).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Wat er gebeurt als een wachtende bon bij het versturen een 409 krijgt, hoort bij de wachtrij van Command (module Command) en is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `WACHTBAAR` | `app.js:5095` |
| Overlay van `/api/declaraties` | `app.js:5223`, `app.js:5231` |
| Kopie op het toestel | `app.js:5283` |
