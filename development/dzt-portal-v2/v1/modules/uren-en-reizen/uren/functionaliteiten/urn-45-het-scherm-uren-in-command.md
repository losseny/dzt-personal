# URN-45 Het scherm Uren in Command

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de week van een medewerker als lijst of als raster, met de weekstatus, de knoppen van de weekroute, de timer, de agendasuggesties en per dag ook ritten en bonnen. Het urenvenster schrijft één regel of per aangevinkte dag één regel over meerdere dagen.
- **Stand in v1:** doorgestuurd: op het portaal opent `#uren` de Uren-app op `/urenapp` (`app.js:115`, `app.js:121`, `app.js:389-390`); `app.dztechnologies.dev` stuurt de eigenaar altijd en een ander zonder eigen Google-sessie naar het portaal, alleen met verbinding en een lege wachtrij (`app.js:129-143`, `app.js:6478`). Wie niet wordt doorgestuurd, krijgt het scherm (`app.js:391`). De routes erachter zijn aan. `[gecontroleerd]`.
- **Wie:** menu-item met `uur.eigen`, `rit.eigen` of `decl.eigen` (`app.js:240`); een andere medewerker kiezen met `uur.alle.lezen` (`app.js:720-721`).
- **Schermen:** Command `#uren` (`toonUren`, `app.js:656-835`; `uurVenster`, `app.js:912-1098`). Op `app.dztechnologies.dev` stuurt de app door naar `/urenapp` op het portaal als er verbinding is en er niets in de wachtrij staat; de eigenaar altijd, een ander alleen zonder eigen Google-sessie (`app.js:117-122`, `app.js:129-143`).
- **Routes, functie of taak:** `GET /api/uren`, `GET /api/weken`, `GET /api/timer`, `GET /api/agendakoppeling`, `GET /api/agenda` (`app.js:665-670`); `POST /api/uren`, `PUT /api/uren/:id`, `DELETE /api/uren/:id` (`app.js:1069-1070`, `app.js:1092`); `GET /api/urenvoorstel?reizen=1` (`app.js:1021`); `GET /api/urenkopie` (`app.js:1038`).
- **Regels:** het venster kent Soort Werk of Reis; Reis zet de taak op `travel hours` van het project en meldt het als die taak ontbreekt (`app.js:924-933`, `app.js:1062`). Tijd als duur of als van–tot; de tijden komen in de notitie (`app.js:949-955`, `app.js:1063`). Met T/m komt er per dag een regel, hooguit 31 dagen, weekend uit tot aangevinkt (`app.js:985-1007`, `urenapp/logica.js:309-319`); elke dag is een eigen `POST /api/uren` met een eigen sleutel en een geweigerde dag wordt gemeld terwijl de rest staat (`app.js:1067-1082`). De kwalificatie is te kiezen (`app.js:896-897`). Een regel met bron `assistent` of `agenda-automatisch` heeft de knop Ongedaan (`app.js:913`, `app.js:1093`). Een vergrendelde regel opent voor een beoordelaar het correctievenster (`app.js:691-693`). In het raster is de schaal 0,55 pixel per minuut (`app.js:769`).
- **Gegevens:** via de genoemde routes.
- **Toets:** geen toets van het scherm gevonden; de routes zitten in `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels van `app.js`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonUren`, `uurVenster`, `projectTaakVelden`, `portaalPlek`, `UrenLogica.dagRijen`, `tijdVeld`, `metTijden` | `app.js:656`, `app.js:912`, `app.js:851`, `app.js:117`, `urenapp/logica.js:309`, `urenapp/logica.js:186`, `urenapp/logica.js:193` |
