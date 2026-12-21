# Facturen: achtergrondtaken

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Taken van deze module

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `factuurmail` | regel (`achtergrond.mjs:45`) | `300_000` | Kijkt voor elk klaarstaand factuurconcept in Gmail of het verstuurd is; zet `verstuurd` of `afwijkend` (FAC-25). Draait alleen als `UREN_PG` niet gezet is | `server.mjs:2262`, `server.mjs:2358-2362`; functie `facturen.mjs:147-162` |

## Uitgestelde stap zonder `elke`

| Stap | Wat hij doet | Vindplaats |
|---|---|---|
| Back-up na uitgeven | Een minuut na een uitgifte een versleutelde dump van `factuur`, `factuur_regel` en `factuur_teller`; één timer tegelijk; alleen aangesloten als `UREN_PG` niet gezet is | `facturen.mjs:548`, `server.mjs:1765`, `backup.mjs:237-245` |

## Taken van andere modules die facturen raken

| Taak | Module | Wat hij met facturen doet | Vindplaats |
|---|---|---|---|
| `harvest-facturen` | Harvest-import (`harvest.mjs`) | Leest elke 10 minuten alle Harvest-facturen in `harvest_factuur`; daardoor schuift ook het volgende factuurnummer op | `server.mjs:1984-1990` |
| `inkoop-exact` (deel `verkoopRonde`) | Inkoop | Stuurt een verstuurde of betaald gezette portaalfactuur naar het verkoopadres van Exact en schrijft `factuur_exact` | `server.mjs:1970-1983`, `inkoop/exact.mjs:193-211` |

Er is geen AI in de taken van deze module.
