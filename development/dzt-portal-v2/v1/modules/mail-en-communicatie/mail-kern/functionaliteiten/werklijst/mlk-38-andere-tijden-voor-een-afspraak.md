# MLK-38 Andere tijden voor een afspraak

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een afspraakkaart zoekt de server nieuwe vrije momenten in de agenda, vanaf de dag na het laatst voorgestelde moment, gooit het vorige AI-concept in DZT weg en laat op de achtergrond een nieuw AI-concept met die tijden maken. Er komt niets in de agenda.
- **Stand in v1:** aan (`mail/routes.mjs:671`). `[gecontroleerd]`.
- **Wie:** `editor` (`mail/werklijst.mjs:720-721`).
- **Schermen:** de werklijst, Andere tijden onder Anders (`app.js:5658-5682`, `mailweergave.js:436`).
- **Routes, functie of taak:** `POST /api/v1/werkitems/:id` met `{ actie: 'andere_tijden', expectedVersion }`, antwoord 202 (`mail/routes.mjs:671`); `andereTijden` (`mail/werklijst.mjs:715-740`).
- **Regels:** alleen bij soort `afspraak`, open, juiste versie (`mail/werklijst.mjs:723-725`). Een eigen concept van de gebruiker blijft staan: 409 `eigen_concept` (`mail/werklijst.mjs:726`). Het vorige AI-concept gaat in DZT weg; in Gmail gooit het systeem niets weg en `vorigeInGmail` zegt dat de gebruiker het daar zelf weggooit (`mail/werklijst.mjs:731-738`). Dezelfde sleutel geeft hetzelfde antwoord (`mail/werklijst.mjs:717-719`).
- **Gegevens:** schrijft `mail_drafts` (weg), `mail_concept_opdracht`, `operations`; leest `mail_werkitem`, de agenda.
- **Toets:** `mail/toets.mjs:1670-1683`.
- **Zekerheid:** `[gecontroleerd]`. `momentenVoor`, `vraagConcept` en `voerConceptUit` staan in de module mail-weging-en-concepten.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `andereTijden` | `mail/werklijst.mjs:715` |
