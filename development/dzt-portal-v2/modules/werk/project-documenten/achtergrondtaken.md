# Project-documenten: achtergrondtaken

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Soort uit de lijst `SOORT` in `achtergrond.mjs` volgens [inventaris/achtergrondtaken.md](../../../inventaris/achtergrondtaken.md).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `document-kopie` | regel | `5 * 60e3` | Haalt van hooguit tien documenten de kopie uit Drive (PDO-05) | `server.mjs:1944-1945`, `documenten/routes.mjs:141` |
| `docmap` | regel | `10 * 60e3` | Maakt voor hooguit vijf nieuwe projecten de documentatiemap, of legt in de schaduw vast (PDO-08) | `server.mjs:1993-2001`, `docmap/docmap.mjs:114` |

Geen taak, wel een regel die bij een verzoek draait:

- Een verbinding die na 4 uur open staat, gaat dicht bij het volgende starten, stoppen of lezen (`werk/projectdoc.mjs:167-168`).
- De rem van Neryx (60 per box per uur) staat in het geheugen van het proces (`neryx/doc.mjs:68`, `neryx/doc.mjs:79-81`).
- Het Live-scherm ververst elke minuut op het toestel (`werk/scherm.js:2958`).
