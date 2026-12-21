# MLK-29 Uren boeken op een gesprek

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vanuit een gesprek tijd boeken op een project en taak. Het wordt een gewone urenregel met dezelfde keuring als het urenscherm en een koppeling tussen uur en gesprek.
- **Stand in v1:** aan (`mail/routes.mjs:753`). `[gecontroleerd]`.
- **Wie:** wie een grant heeft op het gesprek (`mail/werk.mjs:113`); verder de rechten van `uurInvoer` (module Uren).
- **Schermen:** Command `#gesprek/<id>`, het formulier Uren met project, taak, werkdatum, duur en omschrijving (`app.js:4150-4169`, `app.js:4224-4226`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/time-entries` (`mail/routes.mjs:753`); `boekUren` (`mail/werk.mjs:111-123`).
- **Regels:** de keuring is `uurInvoer` uit `uren.mjs` (`mail/werk.mjs:115`). De werkdatum kiest de gebruiker, nooit de maildatum (`mail/werk.mjs:6`, `app.js:4155`). Audit `uur.aangemaakt` met `bron: 'mail'` (`mail/werk.mjs:118`). Dezelfde sleutel geeft dezelfde regel terug (`mail/werk.mjs:114`). Alles in één transactie (`mail/werk.mjs:112`).
- **Gegevens:** schrijft `uur`, `mail_time_entries`, `operations`, `audit_event`.
- **Toets:** `mail/toets.mjs:484`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `boekUren`, `uurInvoer` | `mail/werk.mjs:111`, `uren.mjs:47` |
