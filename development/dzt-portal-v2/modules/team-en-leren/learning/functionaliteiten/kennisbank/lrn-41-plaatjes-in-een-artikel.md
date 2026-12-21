# LRN-41 Plaatjes in een artikel

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een regel `[[beeld:<id>]]` in de tekst van een artikel toont een plaatje dat de server zelf bewaart. Zonder verbinding komt het uit de kopie op het toestel.
- **Stand in v1:** achter `learning` en `learning.kennis` `[gecontroleerd]`.
- **Wie:** wie de kennisbank leest (`learning/kennis.mjs:398`).
- **Schermen:** elk artikel (`learning.js:84-86`).
- **Routes, functie of taak:** `GET /api/learningkennisbeeld?b=<id>` (`learning/kennis.mjs:397-404`).
- **Regels:** het id is 32 hex (`learning/kennis.mjs:400`). Alleen png, jpeg, gif en webp, hooguit 6 MB (`migraties/1011-kennis-beeld.sql:9-11`). Het antwoord mag een week in de cache van de browser blijven (`learning/kennis.mjs:403`). Plaatjes komen uit de laatste Notion-import (LRN-50) of uit Aanpassen (LRN-43).
- **Gegevens:** leest `kennis_beeld`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningkennisbeeld'` | `learning/kennis.mjs:397` |
| `md` (beeldregel) | `learning.js:85` |
