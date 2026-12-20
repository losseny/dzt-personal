# HOM-14 Een ticket afhandelen vanaf Home

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Op een ticketregel in Vandaag te doen staan de knoppen Klaar, Doorzetten en Wacht op klant.
- **Stand in v1:** aan (`portaal/portaal.js:1169-1194`, `portaal/portaal.js:408`). `[gecontroleerd]`.
- **Wie:** Wie het ticket op Nu heeft. Doorzetten alleen met `werk.gebruiken` (`portaal/portaal.js:1170`, `portaal/portaal.js:1176`). De server keurt opnieuw.
- **Schermen:** Home, de lijst Vandaag te doen.
- **Routes, functie of taak:** Geen eigen route. `GET /api/werk/:id` en `PUT /api/werk/:id` (`portaal/portaal.js:1154-1161`).
- **Regels:** Voor het schrijven leest het scherm het ticket opnieuw voor de `row_version` (`portaal/portaal.js:1155-1156`). Een 409 geeft de tekst dat iemand anders het wijzigde (`portaal/portaal.js:1157`). Wacht op klant staat er niet als het ticket al op wacht staat (`portaal/portaal.js:1177`). Doorzetten toont de teamleden uit het ticket zonder de huidige eigenaar (`portaal/portaal.js:1181-1182`). Het schrijven loopt via de weg-rij (HOM-15).
- **Gegevens:** Schrijft via de routes van de module Werk.
- **Toets:** `portaal/toets.mjs:574` (de weg-rij).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ticketActies`, `werkPut`, `doorzetten` | `portaal/portaal.js:1169`, `portaal/portaal.js:1154`, `portaal/portaal.js:1178` |
