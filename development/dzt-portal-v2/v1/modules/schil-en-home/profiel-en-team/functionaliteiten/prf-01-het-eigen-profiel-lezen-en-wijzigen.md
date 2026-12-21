# PRF-01 Het eigen profiel lezen en wijzigen

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega vult zijn functie, zakelijk telefoonnummer, een tekst over zichzelf en zijn specialismen in. Naam en e-mail komen uit het account en zijn hier niet te wijzigen.
- **Stand in v1:** aan; geen flag in de routes (`profiel/routes.mjs:52`, `profiel/routes.mjs:66-74`). `[gecontroleerd]`.
- **Wie:** de eigen kring: ingelogd, geen agent en een rol die niet in `BUITEN_KRING` staat (`agent`, `finance`, `partner`, `marketing`, `klant`, `kantoorscherm`) (`hulp.mjs:13-14`); wie erbuiten valt krijgt 404 (`profiel/routes.mjs:39`).
- **Schermen:** het portaal, `#profiel` (`mijnProfiel`, `portaal/portaal.js:1300-1351`; router `portaal/portaal.js:2784`). Ingangen: het menu onder de avatar rechtsboven (`dzt-schil.js:950-962`) en de avatar op Home (`portaal/portaal.js:471`).
- **Routes, functie of taak:** `GET /api/profiel` (`profiel/routes.mjs:52`); `PUT /api/profiel` (`profiel/routes.mjs:66-74`); keuring `keurProfiel` (`profiel/routes.mjs:25-36`).
- **Regels:** Het adres van `PUT` heeft geen id: alleen het eigen profiel is te wijzigen (`profiel/routes.mjs:65-71`). Een onbekend veld geeft 400 (`profiel/routes.mjs:27`). Functie hooguit 80 tekens, telefoon 30, over mij 400 (`profiel/routes.mjs:11`, `profiel/routes.mjs:28`); een leeg veld wordt `null` (`profiel/routes.mjs:28`). Telefoon: alleen cijfers, spaties, `+`, `-` en haakjes, met minstens zes cijfers (`profiel/routes.mjs:30`). Specialismen: een lijst van teksten, ontdubbeld, hooguit 8, elk hooguit 30 tekens (`profiel/routes.mjs:31-34`). De rij wordt aangemaakt of overschreven (`profiel/routes.mjs:69-71`). Audit `profiel.gewijzigd` zonder inhoud (`profiel/routes.mjs:72`). Het scherm splitst de specialismen op komma's (`portaal/portaal.js:1320-1321`) en toont op dezelfde pagina de kaarten Dit toestel en Meldingen op dit toestel (`portaal/portaal.js:1335-1344`; zie [koppelingen](../koppelingen.md)). De database dwingt dezelfde lengtes af (`migraties/1115-profiel.sql:6-9`).
- **Gegevens:** schrijft `profiel`, `audit_event`; leest `gebruiker`, `profiel`.
- **Toets:** `profiel/toets.mjs:27`, `profiel/toets.mjs:37`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakProfielRoutes`, `keurProfiel`, `MAX` | `profiel/routes.mjs:38`, `profiel/routes.mjs:25`, `profiel/routes.mjs:11` |
| `mijnProfiel` | `portaal/portaal.js:1300` |
| `ikKnop` (menu onder de avatar) | `dzt-schil.js:950` |
