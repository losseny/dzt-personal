# IDT-20 De koppeling resetten en overal uitloggen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder maakt de koppeling van een account met zijn Access- en Google-identiteit los en verwijdert al zijn sessies. De volgende geldige login met het e-mailadres van het account koppelt opnieuw.
- **Stand in v1:** aan (`server.mjs:800-807`).
- **Wie:** `beheer.accounts`; bij het account van de eigenaar of het agent-account alleen de eigenaar (`server.mjs:404-405`).
- **Schermen:** Command, Accounts, het venster van een account, de knop Resetten en overal uitloggen, zichtbaar als er een koppeling of sessie is (`app.js:2959`).
- **Routes, functie of taak:** `POST /api/gebruikers/:id/ontkoppel` (`server.mjs:800-807`).
- **Regels:** `access_issuer`, `access_subject` en `google_subject` worden leeg (`server.mjs:803`); alle rijen in `sessie` van het account gaan weg (`server.mjs:804`). Audit `gebruiker.access_ontkoppeld` (`server.mjs:805`). Er zijn geen wachtwoorden (`server.mjs:798`). Het scherm vraagt eerst om bevestiging (`app.js:2959`).
- **Gegevens:** schrijft `gebruiker`, `sessie` (verwijderen), `audit_event`.
- **Toets:** `toets.mjs:398-402`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gebruikers/:id/ontkoppel'` | `server.mjs:800` |
