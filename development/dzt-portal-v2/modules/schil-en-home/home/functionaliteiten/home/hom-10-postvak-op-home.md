# HOM-10 Postvak op Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De laatste vier regels uit de inbox, nieuw eerst, met het aantal ongelezen.
- **Stand in v1:** aan in de oude Home voor wie niet de rustige Home heeft (`portaal/portaal.js:799`); in de nieuwe Home staat het paneel niet (`portaal/portaal.js:783-786`). `[gecontroleerd]`.
- **Wie:** Iedereen voor wie `GET /api/inbox` iets geeft.
- **Schermen:** Home, oude skin.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/inbox` (`portaal/portaal.js:262`).
- **Regels:** Een tik opent de regel via `window.dztInbox.kies` als die bestaat, anders de link (`portaal/portaal.js:452-453`). Waar een regel naartoe gaat hangt af van het veld `app` (`portaal/portaal.js:213-214`).
- **Gegevens:** Leest via de inboxroute (module Inbox); schrijft niets zelf.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`; `inbox.js` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `postPan`, `SOORT` | `portaal/portaal.js:451`, `portaal/portaal.js:449` |
| `inboxHref` | `portaal/portaal.js:213` |
