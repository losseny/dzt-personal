# PUI-45 Het licentieoverzicht

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per SLC de klant, het project, het product, het aantal device licenses, de XProtect-versie uit de documentatie, Care Plus van en tot met een kleur, de bron en de koppeling; zonder prijzen.
- **Stand in v1:** alleen de eigenaar. `[gecontroleerd]`.
- **Wie:** de eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`, geen agent); ieder ander 404 (`licentie/licentie.mjs:348`). Op het portaal staat de route in `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:292`).
- **Schermen:** tab Licenties op `/sales` (`sales/sales.js:155`, `sales/sales.js:106-147`); een regel in het belletje opent `/sales#licenties` (`inbox/inbox.js:124`).
- **Routes, functie of taak:** `GET /api/licenties` (`licentie/licentie.mjs:350-357`); de query `LIJST` (`licentie/licentie.mjs:334-340`).
- **Regels:**
  - Alleen actuele rijen, op einddatum (`licentie/licentie.mjs:340`).
  - XProtect: de versies van het project, of van alle projecten van de klant als de licentie geen project heeft; anders `onbekend` (`licentie/licentie.mjs:336-338`, `licentie/licentie.mjs:356`).
  - Kleur: groen, oranje bij minder dan 60 dagen, rood als verlopen of zonder datum (`licentie/licentie.mjs:105-109`).
  - Ook de lijsten van actieve klanten en projecten voor het formulier (`licentie/licentie.mjs:354-355`).
- **Gegevens:** leest `licentie`, `klant`, `project`, `projectdoc_software`, `projectdoc`.
- **Toets:** `licentie/toets.mjs:184`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/licenties'`, `LIJST`, `careKleur` | `licentie/licentie.mjs:350`, `licentie/licentie.mjs:334`, `licentie/licentie.mjs:105` |
| `toonLicenties` | `sales/sales.js:106` |
