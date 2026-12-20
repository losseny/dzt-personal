# URN-17 De eigen Google-agenda koppelen en ontkoppelen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een medewerker geeft het portaal toestemming om zijn eigen agenda te lezen en trekt die weer in. Dezelfde route regelt ook de toestemmingen `gmail`, `potlood` en `verstuur` van andere modules.
- **Wie:** `uur.eigen`; de drie andere soorten alleen met `offerte.schrijven` (`uren.mjs:1009-1011`).
- **Schermen:** Command, Instellingen › Persoonlijk (`agendaSectie`, `app.js:1274-1294`, `app.js:3152`); een duwtje op `#uren` (`app.js:821-823`).
- **Routes, functie of taak:** `GET /api/agendakoppeling` (`uren.mjs:996-1000`), `POST /api/agendakoppeling` met `actie` `start`, `auto` of `los` (`uren.mjs:1001-1036`), `GET /api/agendaterug` (`uren.mjs:1038-1053`).
- **Regels:** `start` maakt een PKCE-paar en een `state`, bewaart die in het geheugen van het proces met een geldigheid van 600.000 ms (`uren.mjs:767`, `uren.mjs:1014-1019`) en geeft de URL van Google terug (`uren.mjs:1020`). Op het portaal loopt de terugkeer via `app.dztechnologies.dev` (`uren.mjs:1017`, `uren.mjs:1042`). De terugkomst eist dat de `state` bestaat, niet verlopen is en van dezelfde gebruiker is (`uren.mjs:1044`); de fout gaat als tekst in de omleiding mee (`uren.mjs:1051`). `los` ontkoppelt en zet bij de agenda ook `agenda_auto` uit (`uren.mjs:1032-1033`). Audit `<soort>.gekoppeld` en `<soort>.ontkoppeld` (`uren.mjs:1047`, `uren.mjs:1034`).
- **Gegevens:** schrijft `gebruiker.agenda_auto`; het token staat buiten de database (`migraties/010-agenda-per-persoon.sql:1`).
- **Toets:** `toets.mjs:1029`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; wat `koppel` doet (`agenda.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/agendakoppeling'`, `'GET /api/agendaterug'`, `agendaSectie` | `uren.mjs:1001`, `uren.mjs:1038`, `app.js:1274` |
