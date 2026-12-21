# Uren: achtergrondtaken

**Module:** [Uren](uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `agenda-automaat` | regel | `600_000` | Vanaf 06:00 Nederlandse tijd: voor wie `agenda_auto` aan heeft de zekere afspraken van de laatste drie dagen als uren schrijven, per dag één keer (URN-21). Staat binnen het blok dat niet draait als `UREN_PG` gezet is | `server.mjs:2386-2391`, `server.mjs:2262`, `uren.mjs:734-764` |
| `uren-automaat` | regel | `3600_000` | Vanaf 06:00 Nederlandse tijd: de zekere voorstellen van de eigenaar van deze week tot en met gisteren schrijven, of in de schaduw alleen tellen (URN-25). Zelfde blok | `server.mjs:2393-2398`, `server.mjs:2262`, `uren.mjs:691-727` |
| `uren-herinnering` | regel | `5 * 60e3` | Op een werkdag tussen 17:00 en 20:00 een push naar wie zijn dag nog leeg heeft (URN-39) | `server.mjs:2114-2119`, `urenapp/herinnering.mjs:34-72` |

Alle drie lopen via het register `elke` (`server.mjs:1740-1743`): nooit twee rondes van dezelfde taak tegelijk (`achtergrond.mjs:147`).
