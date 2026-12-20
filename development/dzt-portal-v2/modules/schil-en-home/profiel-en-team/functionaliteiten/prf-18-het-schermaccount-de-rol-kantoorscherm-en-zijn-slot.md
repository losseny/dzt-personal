# PRF-18 Het schermaccount: de rol kantoorscherm en zijn slot

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eigen account voor het scherm op kantoor. Het account ziet alleen het dashboard, kan niets wijzigen en ziet geen klantnamen.
- **Stand in v1:** aan; de rol bestaat in de server en in de database (`server.mjs:324`, `migraties/1196-kantoorscherm.sql:5-6`). Of er in productie een account met deze rol bestaat is `[onbekend]`.
- **Wie:** de rol `kantoorscherm`.
- **Schermen:** `/dashboard`; voor deze rol geeft ook `/` dat scherm (`server.mjs:1573`).
- **Routes, functie of taak:** het slot in de router (`server.mjs:1571-1576`); `KANTOORSCHERM_ROUTES`, `kantoorschermMag`, `KANTOORSCHERM_STATISCH` (`server.mjs:364-366`).
- **Regels:** Voor deze rol bestaat van de API alleen `GET /api/dashboard` (`server.mjs:364`). Van de statische bestanden alleen `/dashboard`, `/dashboard.js`, `/dzt-app.css` en bestanden die geen HTML of JavaScript zijn (`server.mjs:366`, `server.mjs:1574`). Al het andere geeft 404 (`server.mjs:1575`). De rol staat in `BUITEN_KRING` en komt dus niet in profielen, het seizoen, Wie is waar of de eigen stand (`hulp.mjs:13`). Het scherm laadt de schil niet, omdat die profiel en inbox ophaalt (`kantoorscherm/scherm.js:3`). Volgens het commentaar van de migratie heeft de rol geen rechten in `rol_permissie` (`migraties/1196-kantoorscherm.sql:2-3`).
- **Gegevens:** leest `gebruiker` (kolom `rol`).
- **Toets:** `kantoorscherm/toets.mjs:121`, `kantoorscherm/toets.mjs:204`, `kantoorscherm/toets.mjs:215`.
- **Zekerheid:** `[gecontroleerd]`; hoe het account inlogt is niet onderzocht.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KANTOORSCHERM_ROUTES`, `kantoorschermMag`, `KANTOORSCHERM_STATISCH` | `server.mjs:364`, `server.mjs:365`, `server.mjs:366` |
| het slot in de router | `server.mjs:1572` |
| `BUITEN_KRING` | `hulp.mjs:13` |
| de CHECK op `gebruiker.rol` | `migraties/1196-kantoorscherm.sql:6` |
