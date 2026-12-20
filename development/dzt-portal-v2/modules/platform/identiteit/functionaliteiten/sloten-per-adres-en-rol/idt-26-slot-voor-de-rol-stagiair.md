# IDT-26 Slot voor de rol stagiair op app.

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een account met de rol stagiair kan op `app.` alleen een vaste lijst routes aanroepen. De rest van Command geeft 404.
- **Stand in v1:** aan (`server.mjs:1589`).
- **Wie:** de rol stagiair.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** geen route; `stagiairMag` (`server.mjs:337`) met `STAGIAIR_ROUTES` (`server.mjs:327-336`), toegepast in `server.mjs:1589`.
- **Regels:** Het slot geldt niet op `learning.`, `uren.`, `service.`, `projecten.` en `portal.`; daar geldt de lijst van het adres (`server.mjs:1589`). Toegestaan zijn de paden van Learning (`LEARNING_PAD`, en met `GET` `LEARNING_SCHIL`) en de regels in `STAGIAIR_ROUTES` (`server.mjs:337`). Een `GET` op een bestand uit `STATISCH` blijft mogelijk (`server.mjs:1589`). De routes zelf kijken daarnaast naar de rechten van de rol (`server.mjs:326`). Wat er in de lijst staat, hoort bij de modules van die routes.
- **Gegevens:** geen.
- **Toets:** `learning/toets.mjs` gebruikt de rol (niet regel voor regel gelezen); een toets op `stagiairMag` zelf is niet opgezocht.
- **Zekerheid:** `[gecontroleerd]` voor het slot; de dekking in de toetsen is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `STAGIAIR_ROUTES`, `stagiairMag` | `server.mjs:327`, `server.mjs:337` |
| De toepassing | `server.mjs:1589` |
