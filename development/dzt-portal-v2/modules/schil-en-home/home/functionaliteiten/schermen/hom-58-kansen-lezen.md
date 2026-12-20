# HOM-58 Kansen lezen zonder knoppen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Wie geen eigenaar is maar kansen mag lezen, ziet de kansen per fase met naam, waarde, klant, eigenaar van de kans en de volgende actie.
- **Stand in v1:** achter de flag `sales.eigen_pipeline` (beginwaarde false): het veld `kansen` in `GET /api/ik` staat er alleen met die vlag en `deal.lezen` (`server.mjs:666`, `portaal/portaal.js:2797`). `[gecontroleerd]`; beginwaarde false (`migraties/006-koppelingen-en-flags.sql:9`); de stand in productie is `[onbekend]`.
- **Wie:** Niet de eigenaar, niet het agent-account, met `deal.lezen` (`server.mjs:666`).
- **Schermen:** `/#kansen`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/kansen` (`portaal/portaal.js:2581`).
- **Regels:** De fasen staan in een vaste volgorde; een fase zonder kansen wordt niet getoond (`portaal/portaal.js:2578`, `portaal/portaal.js:2587`). Geen knoppen (`portaal/portaal.js:2588-2589`).
- **Gegevens:** Leest via de kansenroute.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kansenLezen`, `FASE_VOLGORDE` | `portaal/portaal.js:2579`, `portaal/portaal.js:2578` |
| Het veld `kansen` | `server.mjs:666` |
