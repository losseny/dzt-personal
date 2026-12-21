# SRV-33 Stamdata: klanten, projecten en taken

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een klant, project of taak aanmaken en een klant of project wijzigen. Deze vijf routes staan in `server.mjs`; de klantkaart en de projecten in Werk hebben daarnaast eigen routes in hun modules.
- **Stand in v1:** aan.
- **Wie:** `beheer.stamdata` (admin en techlead volgens `migraties/003-identiteit-en-rechten.sql:21` en `migraties/1560-techlead-rechten.sql:11`).
- **Schermen:** Command, Instellingen › Accounts & bedrijf (`app.js:2894`, `app.js:2897`, `app.js:3016`). Het commentaar noemt ook de teamkoppeling als aanroeper van `POST /api/klanten` (`server.mjs:830`).
- **Routes, functie of taak:**

| Route | Wat | Audit-actie | Vindplaats |
|---|---|---|---|
| `POST /api/klanten` | klant met naam, optioneel adres en een eerste contactpersoon | `klant.aangemaakt` | `server.mjs:831-839` |
| `PUT /api/klanten/:id` | naam, actief, factuurgegevens, btw-behandeling, taal, betaaltermijn, betaalschema, loopt via een andere klant | `klant.gewijzigd` | `server.mjs:840-875` |
| `POST /api/projecten` | project bij een klant met minstens één taak | `project.aangemaakt` | `server.mjs:876-886` |
| `PUT /api/projecten/:id` | naam, actief, facturatiemodel, integrator, taken | `project.gewijzigd` | `server.mjs:887-913` |
| `POST /api/taken` | taak met naam en factureerbaar | `taak.aangemaakt` | `server.mjs:914-919` |

- **Regels:**
  - Klant: adres hooguit 500 tekens; het contact gaat via `bewaarContact` uit `klanten/crm-schrijf.mjs` (`server.mjs:833-836`). De audit bevat alleen id's (`server.mjs:837`).
  - Klant wijzigen: grenzen op de lengte van de factuurvelden, `btw_behandeling` uit `nl`, `verlegd_eu`, `export`, `taal` uit `nl`, `en`, betaaltermijn 0 tot 120 dagen, factuurmail via `isEmails`, betaalschema via `leesSchema` uit `termijnen.mjs` (`server.mjs:844-853`).
  - Loopt via een andere klant: één niveau, nooit via zichzelf en een klant waar anderen via lopen loopt zelf niet via een ander (`server.mjs:854-861`).
  - Project: `facturatiemodel` uit `nacalculatie`, `vaste_prijs`, `termijnen`, `care`; `geenDubbel` uit `werk/dubbel.mjs` weigert een tweede project voor dezelfde opdracht (`server.mjs:879-880`).
  - Project wijzigen: het facturatiemodel wisselt niet bij een lopend Care-contract (`server.mjs:892-895`); de integrator is een andere, actieve klant (`server.mjs:899-904`); taken worden uitgezet en niet gewist (`server.mjs:905-910`).
  - Er is in `server.mjs` geen route om een klant, project of taak te verwijderen en geen route om een taak te wijzigen.
- **Gegevens:** schrijft `klant`, `project`, `project_taak`, `taak`, `audit_event`; leest `care_contract`.
- **Toets:** `toets.mjs:336` (rechtenmatrix), `toets.mjs:838` (project bij Care).
- **Zekerheid:** `[gecontroleerd]`. `bewaarContact`, `geenDubbel` en `leesSchema` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanten'`, `'PUT /api/klanten/:id'` | `server.mjs:831`, `server.mjs:840` |
| `'POST /api/projecten'`, `'PUT /api/projecten/:id'` | `server.mjs:876`, `server.mjs:887` |
| `'POST /api/taken'` | `server.mjs:914` |
