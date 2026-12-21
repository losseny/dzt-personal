# Learning: achtergrondtaken

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `learning-push` | regel (`achtergrond.mjs:43`) | `5 * 60e3` | De herinnering bij een openstaande ochtendtaak, hooguit één per persoon per werkdag tussen 10:30 en 17:00; in de schaduw alleen vastleggen (LRN-27) | `server.mjs:2107-2111`, `learning/push.mjs:27-64` |
| `learning-week` | ai (`achtergrond.mjs:39`) | `30 * 60e3` | Op vrijdag vanaf 16:00 de volgende week klaarzetten voor wie `per_week` heeft (LRN-08). Claimt zijn periode voor het model (`CLAIMT_PERIODE`, `achtergrond.mjs:60`) | `server.mjs:2234-2240`, `learning/stof.mjs:549-564` |

Geen taak meer: de uurlijkse ronde `learning-kennis`, die de kennisbank uit Notion las, bestaat niet meer; in `server.mjs` staat alleen het commentaar (`server.mjs:1938`; `CLAUDE.md:1909`).

Wat in de achtergrond draait zonder taak: de AI-controle van een losse opdracht en van de vijf vragen start na het verzoek in hetzelfde proces, zonder wachtrij (`learning/routes.mjs:115-124`, `learning/routes.mjs:453`, `learning/routes.mjs:581`).

Wat met de hand draait (opdrachtregel): de batch per persoon, de filmpjes, de vijf vragen, een voorbeeld (`scripts/learning.mjs:78-108`) en de laatste Notion-import (`learning/kennis.mjs:508-525`).
