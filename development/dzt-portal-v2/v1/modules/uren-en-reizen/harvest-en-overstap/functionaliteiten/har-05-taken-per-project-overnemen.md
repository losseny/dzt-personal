# HAR-05 Taken per project overnemen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** welke taken bij welk project horen (in Harvest `task_assignments`), met factureerbaar en actief.
- **Stand in v1:** aan, als deel van de import (HAR-01).
- **Wie:** de import (eigenaar van de database).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importeer` (`harvest.mjs:103-110`).
- **Regels:** gelezen uit `/task_assignments?per_page=2000` (`harvest.mjs:60`). Project en taak worden gezocht op hun `harvest_id` (`harvest.mjs:104-105`). Bij een bestaande combinatie van project en taak worden factureerbaar, actief, `harvest_id` en `harvest` overschreven (`harvest.mjs:106-107`). Factureerbaar en actief zijn standaard waar (`harvest.mjs:108`). Ontbreekt project of taak, dan telt de regel als `overgeslagen` (`harvest.mjs:109`). Het uurtarief van de koppeling blijft in `harvest` staan en wordt gebruikt door HAR-06.
- **Gegevens:** schrijft `project_taak`; leest `project`, `taak`.
- **Toets:** `toets.mjs:113` (telling `projecttaken`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De lus over `assignments` | `harvest.mjs:103` |
| De tabel | `migraties/001-basis.sql:47-55` |
