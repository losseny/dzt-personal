# RGL-33 Import en overstap uit het Notion-archief

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdracht op de server neemt alle ketens en stappen uit `notion_archief` over in `crm_pagina`. Met `--overstap` gaat daarna de flag `ketens.postgres` aan. Zonder argument toont de opdracht de stand.
- **Stand in v1:** aan, alleen met de hand. `[gecontroleerd]`.
- **Wie:** wie de opdracht op de server draait, met de databaserol `eigenaar` (`ketens/ketens-db.mjs:79-80`).
- **Schermen:** geen scherm; `node ketens/ketens-db.mjs [--import|--overstap]`.
- **Routes, functie of taak:** `importKetens` (`ketens/ketens-db.mjs:65-76`), het blok onderaan (`ketens/ketens-db.mjs:78-91`).
- **Regels:**
  - Leest pagina's in `notion_archief` met de ketens-database als ouder, zonder fout en met velden (`ketens/ketens-db.mjs:66-67`).
  - Opnieuw importeren overschrijft alleen een pagina die hier niet na de vorige import is bewerkt; de tellers `rijen` en `behouden` (`ketens/ketens-db.mjs:70-74`).
  - `--overstap` zet `feature_flag` direct op aan (`ketens/ketens-db.mjs:84`).
  - De stand toont de flag en het aantal ketens en stappen (`ketens/ketens-db.mjs:86-88`).
  - Volgens het commentaar eerst `node notion-archief/archiveer.mjs` (`ketens/ketens-db.mjs:7`, module Notion-archief).
- **Gegevens:** leest `notion_archief`; schrijft `crm_pagina`, `feature_flag`.
- **Toets:** `ketens/toets-db.mjs:19-34`, `ketens/toets-db.mjs:84`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importKetens` | `ketens/ketens-db.mjs:65` |
