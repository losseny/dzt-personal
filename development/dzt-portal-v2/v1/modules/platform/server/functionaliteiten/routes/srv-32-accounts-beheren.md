# SRV-32 Accounts beheren

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder maakt een account, wijzigt naam, e-mailadres, rol, actief en normuren, zet modules per persoon uit, ontkoppelt de login en verwijdert een account zonder gegevens.
- **Stand in v1:** aan.
- **Wie:** `beheer.accounts` (admin en techlead volgens `migraties/003-identiteit-en-rechten.sql:21` en `migraties/1560-techlead-rechten.sql:9`). De rollen `admin` en `techlead` geeft alleen de eigenaar (`server.mjs:395-399`).
- **Schermen:** Command, Instellingen › Accounts & bedrijf (`app.js:3127`, `toonBeheer` `app.js:2851`, `app.js:2874`, `app.js:2939-2960`).
- **Routes, functie of taak:**

| Route | Wat | Audit-actie | Vindplaats |
|---|---|---|---|
| `POST /api/gebruikers` | account maken met e-mail, naam en rol | `gebruiker.aangemaakt` | `server.mjs:751-759` |
| `PUT /api/gebruikers/:id` | rol, actief, naam, e-mail, normuren wijzigen | `gebruiker.gewijzigd` | `server.mjs:760-787` |
| `POST /api/gebruikers/:id/toegang` | de lijst van modules die uit staan vervangen | `gebruiker.toegang` | `server.mjs:789-797` |
| `POST /api/gebruikers/:id/ontkoppel` | de koppeling met Access en Google wissen en alle sessies weg | `gebruiker.access_ontkoppeld` | `server.mjs:800-807` |
| `DELETE /api/gebruikers/:id` | account verwijderen | `gebruiker.verwijderd` | `server.mjs:810-829` |

- **Regels:**
  - Een rol moet in `ROLLEN` staan (negen rollen); `agent` mag alleen blijven op het agent-account (`server.mjs:324`, `server.mjs:754`, `server.mjs:762`, `server.mjs:773-774`).
  - Normuren per week: tekst met hooguit één decimaal, 0 tot 80 (`server.mjs:768`).
  - Je eigen rol, actief en e-mailadres kun je niet wijzigen (`server.mjs:770`); je eigen account verwijder je niet (`server.mjs:812`).
  - Het account van de eigenaar wijzigt alleen de eigenaar zelf; het agent-account ook (`accountVoor`, `server.mjs:401-407`).
  - Een ander e-mailadres wist de koppelingen met Access en Google; een ander adres of inactief wist alle sessies (`server.mjs:775-783`).
  - Modules uitzetten: alleen sleutels uit `MODULES`; de oude lijst wordt gewist en de nieuwe ingevoegd met `gezet_door` (`server.mjs:791-794`).
  - Verwijderen: niet het account van de eigenaar en niet het agent-account (`server.mjs:815-816`). De server vraagt de database welke tabellen naar `gebruiker` verwijzen en weigert met 409 zodra er in één daarvan een rij is (`server.mjs:817-825`). Tabel- en kolomnamen gaan door `pgIdent` (`server.mjs:456`, `server.mjs:823`).
- **Gegevens:** schrijft `gebruiker`, `gebruiker_uit`, `sessie`, `audit_event`; leest `pg_constraint` en `pg_attribute`.
- **Toets:** `toets.mjs:377` (wijzigen, ontkoppelen, verwijderen, de hoge rollen), `toets.mjs:2185` (toegang per persoon), `toets.mjs:336` (rechtenmatrix).
- **Zekerheid:** `[gecontroleerd]`. De regel `e-mail` wordt gekeurd met een eigen patroon in `server.mjs:754` en `server.mjs:766`, niet met `isEmail` uit `hulp.mjs`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `accountVoor` | `server.mjs:401` |
| `magRolGeven`, `HOGE_ROLLEN` | `server.mjs:397-398` |
| `ROLLEN` | `server.mjs:324` |
| `pgIdent` | `server.mjs:456` |
| Tabel `gebruiker_uit` | `migraties/018-toegang-per-persoon.sql:4` |
