# HR en offboarding: achtergrondtaken

**Module:** [HR en offboarding](hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `offboarding` | regel | `3600e3` | Leest op werkdagen de Notion-pagina en bewaart het model in `instelling`; in het weekend en op feestdagen niets | `server.mjs:2273`, `achtergrond.mjs:44`, `offboarding/routes.mjs:69-72` |

HR heeft geen achtergrondtaak: de cijfers worden bij elke aanvraag gerekend (`hr/routes.mjs:58`, `hr/routes.mjs:83`).
