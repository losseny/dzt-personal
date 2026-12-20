# HOM-57 Offertes lezen zonder knoppen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Wie geen eigenaar is maar offertes mag lezen, ziet de verstuurde en de besloten offertes met nummer, versie, klant, titel, status, geldigheid, het bedrag zonder btw en een link naar de PDF.
- **Stand in v1:** aan (`portaal/portaal.js:2556-2577`, `portaal/portaal.js:2796`). `[gecontroleerd]`.
- **Wie:** Wie `offerte.lezen` heeft en geen `ik.command` (`portaal/portaal.js:2796`, `dzt-schil.js:677`).
- **Schermen:** `/#offertes`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/offertes`, `GET /api/offertes/:id/pdf` (`portaal/portaal.js:2559`, `portaal/portaal.js:2569`).
- **Regels:** Alleen offertes met de status `verstuurd`, `akkoord`, `afgewezen` of `vervallen` (`portaal/portaal.js:2553`, `portaal/portaal.js:2559`). Verstuurde offertes staan bovenaan op geldigheid; een verstuurde offerte waarvan de geldigheid voorbij is krijgt het label Verlopen (`portaal/portaal.js:2561`, `portaal/portaal.js:2571`). Geen knoppen behalve de PDF. In de vaste tekst op het scherm staat een naam hard (`portaal/portaal.js:2574`, naam niet overgenomen). Het commentaar zegt dat deze paden niet in de lijst voor offline staan en dat de server `no-store` stuurt (`portaal/portaal.js:2551-2552`).
- **Gegevens:** Leest via de offerteroutes.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offertesLezen` | `portaal/portaal.js:2556` |
| `portaalLeesMag` | `server.mjs:1550` |
