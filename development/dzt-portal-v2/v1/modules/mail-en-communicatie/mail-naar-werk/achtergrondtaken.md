# Mail naar werk: achtergrondtaken

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De kolom Soort komt uit `SOORT` in `achtergrond.mjs` (`achtergrond.mjs:39`, `achtergrond.mjs:41`).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `mail-ronde` | ai | `5 * 60e3` | Op werkdagen om 08 en 13 uur één keer: nieuwe zakelijke mail beoordelen en taken in projecten zetten of in de schaduw vastleggen (MLN-01 tot en met MLN-04). Staat in `CLAIMT_PERIODE` | `server.mjs:1867-1872`, `mail/mailronde.mjs:179`, `achtergrond.mjs:60` |
| `mail-koppelregel` | regel | `10 * 60e3` | Gesprekken zonder project aan een project koppelen of vastleggen (MLN-08) | `server.mjs:1873-1877`, `mail/koppelregel.mjs:115` |
| `mail-projectlog` | regel | `10 * 60e3` | Een regel per bericht in het projectlog of vastleggen (MLN-11) | `server.mjs:1879-1883`, `mail/projectlog-regel.mjs:18` |
| `mail-projectbijlage` | regel | `10 * 60e3` | Bijlagen naar Drive en Documenten of vastleggen (MLN-15) | `server.mjs:1889-1894`, `mail/projectbijlage.mjs:25` |
| `mail-planblok` | regel | `15 * 60e3` | Werkblokken in de agenda zetten of in de schaduw kiezen (MLN-16) | `server.mjs:1919-1923`, `mail/planblok.mjs:310` |
| `mail-weging` (deel) | ai | `60_000` | Na de actieronde voert `voerActiesUit` hooguit drie geplande mailacties uit (MLN-25 tot en met MLN-29). De taak zelf hoort bij mail-weging-en-concepten | `server.mjs:1896`, `server.mjs:1905-1906` |
| `reiskosten` (deel) | regel | `30 * 60e3` | Gebruikt `werkblokVoorstel` en `zetWerkblok` voor een werkblok van 30 minuten. De taak zelf hoort bij een andere module | `server.mjs:1926-1931` |

Geen eigen taak, maar opdrachtregels op de server: `node mail/mailronde.mjs` (MLN-07) en `node mail/todo-db.mjs --overstap|--import` (MLN-33).
