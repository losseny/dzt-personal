# IDT-21 Een account verwijderen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder verwijdert een account dat nog nergens gegevens heeft. Heeft het gegevens, dan weigert de server en blijft inactief zetten over.
- **Stand in v1:** aan (`server.mjs:810-829`).
- **Wie:** `beheer.accounts`.
- **Schermen:** Command, Accounts, het venster van een account, de knop Verwijderen, niet bij het eigen account (`app.js:2960`).
- **Routes, functie of taak:** `DELETE /api/gebruikers/:id` (`server.mjs:810-829`).
- **Regels:** Het eigen account kan niet (`server.mjs:812`); het account van de eigenaar en het agent-account ook niet (`server.mjs:815-816`). De server vraagt de database welke tabellen naar `gebruiker` verwijzen en kijkt per verwijzing of er een rij is (`server.mjs:817-824`). Is er een, dan volgt 409 met de namen van die tabellen (`server.mjs:825`). Een sessie telt niet als gegevens: `sessie` verdwijnt mee met het account (`migraties/401-google-login.sql:7`, `migraties/401-google-login.sql:10`). Audit `gebruiker.verwijderd` met het e-mailadres (`server.mjs:827`).
- **Gegevens:** schrijft `gebruiker` (verwijderen), `audit_event`; leest de catalogus van de database.
- **Toets:** `toets.mjs:414-422`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/gebruikers/:id'` | `server.mjs:810` |
| `pgIdent` | `server.mjs:456` |
