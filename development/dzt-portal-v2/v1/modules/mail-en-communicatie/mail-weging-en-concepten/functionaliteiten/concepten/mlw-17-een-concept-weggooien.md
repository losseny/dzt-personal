# MLW-17 Een concept weggooien in DZT

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker gooit een concept in DZT weg. Het gesprek en de taak blijven; de revisies blijven bestaan. In Gmail gebeurt niets.
- **Stand in v1:** aan (`mail/routes.mjs:876`). `[gecontroleerd]`.
- **Wie:** de eigenaar van het concept met een `editor`-grant (`mail/concepten.mjs:303-305`).
- **Schermen:** het opstelscherm in Command (`app.js:4573`); Weg op een voorstel in Command en in het portaal (`app.js:4808`, `portaal/portaal.js:2061-2140`); het losse venster (`mailclient/scherm.js:283`).
- **Routes, functie of taak:** `POST /api/v1/drafts/:id/discard` (`mail/routes.mjs:876`), `weg` (`mail/concepten.mjs:303-311`).
- **Regels:** verwachte revisie verplicht (`mail/concepten.mjs:305`); stand `discarded` met een nieuwe revisie (`mail/concepten.mjs:306`); audit `draft.discarded` (`mail/concepten.mjs:308`). De app mag concepten niet echt wissen (`migraties/106-mail-concepten.sql:64-66`).
- **Gegevens:** schrijft `mail_drafts`, `mail_draft_revisions`, `audit_events`, `operations`.
- **Toets:** `mail/toets.mjs:449` (weggooien); `voorstel-toets.mjs:168` (Weg).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `weg` | `mail/concepten.mjs:303` |
