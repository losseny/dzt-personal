# HOM-08 Wacht op jou

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Wat een collega je vroeg of op je naam zette en waar je nog niets mee deed, met wie het was. Voor de eigenaar komen hier ook de voorstellen bij (zie HOM-27).
- **Stand in v1:** aan (`portaal/portaal.js:362-379`). `[gecontroleerd]`.
- **Wie:** Wie `werk.gebruiken` of `werk.eigen` heeft (`portaal/portaal.js:257`).
- **Schermen:** Home, alle skins.
- **Routes, functie of taak:** Geen eigen route. Leest het veld `wacht` uit `GET /api/mijnwerk` (`portaal/portaal.js:364`).
- **Regels:** Hooguit acht regels; daarna één regel met het aantal dat er meer is (`portaal/portaal.js:366-367`). Een vraag toont wie het vroeg en de tekst; anders dat iemand het op je naam zette (`portaal/portaal.js:211`). De titel wordt na 90 tekens afgekapt (`portaal/portaal.js:212`). Wat hier staat komt niet nog eens als Nieuw of als Ticket in Vandaag te doen (`portaal/portaal.js:383`, `portaal/portaal.js:408`). Het paneel bestaat altijd, zodat later binnengekomen regels erbij kunnen; leeg is het in de oude Home verborgen (`portaal/portaal.js:369`, `portaal/portaal.js:797`).
- **Gegevens:** Leest via `GET /api/mijnwerk` (module Werk); schrijft niets.
- **Toets:** `portaal/toets.mjs:485`.
- **Zekerheid:** `[gecontroleerd]`; `wachtOpJou` in `werk/lezers.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wacht`, `wachtPan`, `wachtDoel`, `bijWacht` | `portaal/portaal.js:364-372` |
| `wachtTekst`, `wachtSub` | `portaal/portaal.js:211-212` |
