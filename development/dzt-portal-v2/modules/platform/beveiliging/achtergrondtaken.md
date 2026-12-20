# Beveiliging: achtergrondtaken

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit de lijst `SOORT` in `achtergrond.mjs:47`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `beveiliging` | regel | `30 * 60e3` | De ronde van de bot: ophalen uit de drie bronnen op hun eigen tempo, matchen en in de stand `aan` tickets, belletjes, mailvoorstellen, dagmail en teammail (BEV-19) | `server.mjs:2194-2198`, `beveiliging/bot.mjs:222-236` |
| `beveiliging-tekst` | ai | `30 * 60e3` | Hooguit vijf meldingen met een treffer laten samenvatten door het model (BEV-11) | `server.mjs:2199`, `beveiliging/bot.mjs:206-219` |

Binnen de taak `beveiliging` heeft elke bron een eigen tempo, gemeten aan `beveiliging_cursor.op`: KEV 12 uur, MSRC 6 uur, CVE 4 uur (`beveiliging/bot.mjs:49`, `beveiliging/bot.mjs:56`, `beveiliging/bot.mjs:68`).

Beide taken lopen via het register `elke`; een taak die nog bezig is start geen tweede ronde (`achtergrond.mjs:144-147`). De twee taken staan direct in het startblok van de server (`server.mjs:1694`) en niet binnen het blok `if (!process.env.UREN_PG)` dat op `server.mjs:2262` begint.
