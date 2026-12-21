# PUI-16 Extra werk en gebeurtenissen in het rapport

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** regels uit het projectlog met het vinkje In het opleverrapport staan op de opleverpagina en in het rapport onder Extra werk en gebeurtenissen.
- **Stand in v1:** per project en achter de flag `werk` (false). Het vinkje zelf zet je in het projectlog (module Projecten). `[gecontroleerd]`.
- **Wie:** iedereen die de oplevering leest; aanpassen op de projectpagina (`oplevering/scherm.js:192`).
- **Schermen:** het vak Extra werk en gebeurtenissen op `/oplevering`, alleen lezen (`oplevering/scherm.js:189-192`).
- **Routes, functie of taak:** `extraVan` (`oplevering/oplevering.mjs:222`), gebruikt door `GET /api/oplevering/:id`, `PUT …/punt`, `POST …/punten`, `PUT /api/oplevering/:id` en het vastleggen.
- **Regels:**
  - Alleen regels met `in_rapport` en zonder `weg`, op datum (`oplevering/oplevering.mjs:222`).
  - Soort `meerwerk` heet Extra werk, `gebeurtenis` Gebeurtenis, de rest Notitie (`oplevering/oplevering.mjs:36`, `oplevering/oplevering.mjs:125`).
  - De extra regels tellen mee in de stand, zodat een nieuwe regel na het tonen het tekenen tegenhoudt (`oplevering/oplevering.mjs:223-225`).
  - Bij vastleggen gaan ze mee in de `snapshot` (`oplevering/oplevering.mjs:261`).
- **Gegevens:** leest `project_log` (kolom `in_rapport` uit `migraties/1241-projectlog-rapport.sql:6`).
- **Toets:** `oplevering/toets.mjs:157`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `extraVan`, `standMet`, `EXTRA_SOORT` | `oplevering/oplevering.mjs:222`, `oplevering/oplevering.mjs:224`, `oplevering/oplevering.mjs:36` |
