# RIT-08 Parkeerbonnen bij een rit

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een parkeerbon (een declaratie) kan naar een rit met een auto wijzen. Deze module toont de gekoppelde bonnen bij de rit en maakt ze los als het vervoer geen auto meer is. Het koppelen zelf doet de module Declaraties.
- **Stand in v1:** aan; geen flag (`ritten.mjs:46-49`).
- **Wie:** wie de rit wijzigt of corrigeert (RIT-03, RIT-15).
- **Schermen:** Command, het ritvenster en de samenvatting (`app.js:1695`, `app.js:1814-1834`).
- **Routes, functie of taak:** `bonnenLos` in `PUT /api/ritten/:id` en `POST /api/ritten/:id/correctie` (`ritten.mjs:229`, `ritten.mjs:240`); `parkeren` in `GET /api/ritten` (`ritten.mjs:190-191`). Koppelen: `POST /api/declaraties/:id/rit` (module Declaraties, `app.js:1867`).
- **Regels:**
  - Een auto is `eigen_auto`, `zaak_auto` of `huurauto` (`ritten.mjs:46`).
  - Bij ander vervoer wordt `rit_id` van de bonnen leeg met een hogere `row_version`; de bon blijft (`ritten.mjs:47-49`).
  - De database staat `rit_id` alleen toe bij soort `parkeren` (`migraties/028-rit-parkeerbon.sql:5`).
- **Gegevens:** schrijft `declaratie.rit_id`; leest `declaratie`.
- **Toets:** `toets.mjs:2251` en de regels daarna (parkeerbon koppelen, los bij ander vervoer, rit weg = koppeling weg).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bonnenLos`, `MET_AUTO`, `parkeerVak` | `ritten.mjs:48`, `ritten.mjs:46`, `app.js:1833` |
