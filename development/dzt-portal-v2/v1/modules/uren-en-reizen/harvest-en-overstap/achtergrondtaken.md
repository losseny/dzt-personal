# Harvest en overstap: achtergrondtaken

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `harvest-facturen` | regel | `10 * 60e3` | Alle Harvest-facturen in `harvest_factuur` bijwerken (HAR-11); alleen als de sleutel bij de start leesbaar was | `server.mjs:1986-1990`, `achtergrond.mjs:47` |

Geen achtergrondtaak, maar wel buiten een scherm:

| Wat | Hoe | Vindplaats |
|---|---|---|
| De import (HAR-01) | Opdrachtregel `npm run import` | `package.json:10`, `harvest.mjs:191` |
| Harvest afkoppelen (HAR-15) | Eenmalige geplande Windows-taak op 28 november 2026 om 07:00 volgens het commentaar | `scripts/harvest-afkoppelen.mjs:2-3` |

Een geplande import van uren door de server is niet gevonden: `importeer` wordt alleen aangeroepen vanuit `harvest.mjs:204` en `scripts/harvest-afkoppelen.mjs:28`.
