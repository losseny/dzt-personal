# KNS-27 De fase van een kans wijzigen via Opvolgen

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Opvolgen een stille kans op Onderhandeling, Offerte uit, Gewonnen of Verloren zetten, na een vraag met van en naar.
- **Stand in v1:** achter de flag `cc.opvolgen` (false). Command `#opvolgen` is doorgestuurd (KNS-26). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het adres van de eigenaar) met de flag `cc.opvolgen` aan; anders 404 (`opvolgen/routes.mjs:25-27`). Het Kantoor roept dezelfde route aan in het proces (`server.mjs:604`).
- **Schermen:** Command `#opvolgen`, de knoppen onder ••• en het venster "Status in Notion" (`app.js:8661-8672`, `app.js:8711-8714`).
- **Routes, functie of taak:** `POST /api/opvolgen { opdracht, status: { deal, naar, van } }` (`opvolgen/routes.mjs:65-82`).
- **Regels:** `opdracht` is een uuid; een bekende opdracht geeft `al: true` (`opvolgen/routes.mjs:67-70`). `deal` is het interne id (`opvolgen/routes.mjs:29`). `naar` een van de zes fases en niet de huidige (409) (`opvolgen/routes.mjs:75-76`). Schrijven via `wijzigKans` met de verwachte fase `van` (of de huidige); staat de kans intussen anders, dan 409 en niets geschreven (`opvolgen/routes.mjs:78`, `salesdb/kansen.mjs:172`). Daarna een regel `deal_opvolging` soort `status` en audit `deal.status` met van en naar (`opvolgen/routes.mjs:79-80`).
- **Gegevens:** schrijft `deal`, `deal_historie`, `deal_opvolging`, `audit_event`.
- **Toets:** `opvolgen/toets.mjs:125`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het blok `status` in `'POST /api/opvolgen'`, `vindDeal` | `opvolgen/routes.mjs:72`, `opvolgen/routes.mjs:28` |
| `statusZet` | `app.js:8662` |
