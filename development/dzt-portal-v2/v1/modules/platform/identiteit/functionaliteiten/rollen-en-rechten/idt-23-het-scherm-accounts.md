# IDT-23 Het scherm Accounts

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder ziet alle accounts met naam, e-mailadres, rol, normuren en of het account gekoppeld is, zoekt erin, toont ook inactieve accounts en opent een account om het te wijzigen.
- **Stand in v1:** aan in Command (`app.js:2855-2875`). In de bestanden van het portaal (`portaal/`) is geen aanroep van `/api/gebruikers` gevonden.
- **Wie:** `beheer.accounts` (`app.js:2855`).
- **Schermen:** Command, `#instellingen/accounts` (`app.js:574`, `app.js:3127`); het oude adres `#beheer` verwijst daarheen (`app.js:386-388`).
- **Routes, functie of taak:** de lijst komt uit `GET /api/lijsten` (`server.mjs:533-544`), een route van de module server; het scherm is `toonBeheer` (`app.js:2851-2875`) met `accountVenster` (`app.js:2926-2962`).
- **Regels:** De lijst met accounts komt alleen mee voor wie `uur.alle.lezen` of `beheer.accounts` heeft (`server.mjs:533`). Per account gaan mee: e-mail, naam, rol, actief, normuren, of er een Access- en een Google-koppeling is, het aantal geldige sessies en de modules die uit staan (`server.mjs:534-537`). De modules die de rol geeft gaan alleen mee met `beheer.accounts` (`server.mjs:544`). Het venster toont met welke login het account gekoppeld is en het aantal actieve sessies (`app.js:2952-2955`). De keuzelijst van rollen in het scherm is dezelfde als `ROLLEN` (`app.js:2857`, `app.js:2932`). In hetzelfde venster staan de limieten van de koppeling van Claude; die horen bij een andere module (`app.js:2956`, zie [koppelingen](../../koppelingen.md)).
- **Gegevens:** leest `gebruiker`, `sessie`, `rol_permissie`, `gebruiker_uit` via `GET /api/lijsten`.
- **Toets:** geen toets van het scherm gevonden; de routes zijn getoetst in `toets.mjs` (IDT-16, IDT-18 tot en met IDT-22).
- **Zekerheid:** `[gecontroleerd]`. De rest van `toonBeheer` (stamdata, bedrijf, overstap) is niet gelezen: dat hoort bij andere modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonBeheer` | `app.js:2851` |
| `accountVenster` | `app.js:2926` |
| De gebruikers in `lijsten` | `server.mjs:533-544` |
