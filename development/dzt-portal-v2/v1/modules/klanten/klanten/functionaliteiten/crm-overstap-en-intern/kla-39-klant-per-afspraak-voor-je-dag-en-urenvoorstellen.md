# KLA-39 Klant per afspraak voor Je dag en urenvoorstellen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een lijst afspraken uit de agenda per afspraak de klant, via de deelnemers. Gebruikt door de urenvoorstellen en de lezers van het Kantoor.
- **Stand in v1:** aan, zonder flag; alleen in het proces (`klanten/routes.mjs:239`, `klanten/routes.mjs:260`). `[gecontroleerd]`.
- **Wie:** de gebruiker voor wie het proces leest, met diens rechten (`server.mjs:595-596`).
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `GET /api/klanten` met `items` in het proces (`klanten/routes.mjs:240`, `klanten/routes.mjs:260`), `klantPerAfspraak` (`klanten/kern.mjs:148-156`); aangeroepen als `urenKlanten` (`server.mjs:596`) en via `zetLezers` (`server.mjs:633`).
- **Regels:** over HTTP nooit `items` (`klanten/routes.mjs:239`); alleen afspraken die `agendaSuggesties` overlaat (`klanten/routes.mjs:260`); een afspraak krijgt alleen een klant als de deelnemers bij precies één klant horen (`klanten/kern.mjs:144-156`); zonder gelezen klantgegevens `afspraken: null` (`klanten/routes.mjs:260`).
- **Gegevens:** de klantgegevens van KLA-10.
- **Toets:** `klanten/toets.mjs:255`.
- **Zekerheid:** `[gecontroleerd]`. Hoe `uren.mjs` het gebruikt staat in de module Uren (`uren.mjs:192`, `uren.mjs:417`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klantPerAfspraak` | `klanten/kern.mjs:148` |
| `urenKlanten` | `server.mjs:596` |
