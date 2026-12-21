# IDT-18 Een account aanmaken

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder maakt een account met e-mailadres, naam en rol. Het account is daarna te koppelen bij de eerste login met dat adres.
- **Stand in v1:** aan (`server.mjs:751-759`).
- **Wie:** `beheer.accounts`; de rol admin of techlead geeft alleen de eigenaar (IDT-22).
- **Schermen:** Command, Accounts, de regel onder de tabel met naam, e-mail, rol en Toevoegen (`app.js:2856-2857`, `app.js:2874`).
- **Routes, functie of taak:** `POST /api/gebruikers` (`server.mjs:751-759`).
- **Regels:** Het e-mailadres gaat naar kleine letters en moet de vorm van een adres hebben; naam en een rol uit `ROLLEN` zijn verplicht (`server.mjs:753-754`). De rollen agent en klant zijn zo niet te geven (`server.mjs:324`, `server.mjs:754`). Audit `gebruiker.aangemaakt` met e-mail en rol (`server.mjs:757`). De database eist een uniek e-mailadres in kleine letters (`migraties/001-basis.sql:7`). Er is geen wachtwoord en er gaat geen uitnodiging uit vanuit deze route (`server.mjs:751-759`).
- **Gegevens:** schrijft `gebruiker`, `audit_event`.
- **Toets:** `toets.mjs:337`, `toets.mjs:354`, `toets.mjs:378-394`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gebruikers'` | `server.mjs:751` |
| De regel in het scherm | `app.js:2874` |
