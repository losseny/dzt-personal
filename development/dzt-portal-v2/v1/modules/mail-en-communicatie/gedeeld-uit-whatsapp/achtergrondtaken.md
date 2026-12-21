# Gedeeld uit WhatsApp: achtergrondtaken

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md) en `achtergrond.mjs:40`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `deel` | ai | `2 * 60e3` | Het oudste wachtende bericht laten voorstellen door het model en het voorstel bewaren (DEL-04). Gaf de ronde iets, dan wekt hij zichzelf meteen opnieuw | `server.mjs:2307-2311`, `deel/routes.mjs:59-75` |

## Wekken

- `wek('deel')` na `POST /api/deel` (`deel/routes.mjs:50`).
- `wekNa(db, 'deel', ...)` na `POST /api/gedeeld`: wacht tot de rij met status `wacht` na de commit zichtbaar is (`deel/routes.mjs:104`, `achtergrond.mjs:255-260`).
- De ronde wekt zichzelf als hij niet `leeg` gaf (`server.mjs:2309`).
- Opnieuw wekt niet (`deel/routes.mjs:133-139`).
- Volgens het commentaar was de vaste tik eerder 15 s (`server.mjs:2307`).

## Bij de start

`deelHerstart` zet `bezig` terug op `wacht` voordat de taak start (`server.mjs:2306`, `deel/routes.mjs:56`); zie DEL-05.

Het register `elke` zorgt dat er nooit twee rondes van dezelfde taak tegelijk lopen (`CLAUDE.md:1042-1043`, `achtergrond.mjs:191`) `[alleen documentatie]` voor de werking van `elke`, die in deze module niet is gelezen.
