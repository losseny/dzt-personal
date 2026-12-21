# KLA-35 Import uit het Notion-archief

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script dat de klanten, contactpersonen, projecten en contracten uit het Notion-archief in `crm_pagina` zet en met `--overstap` de flag `crm.postgres` aanzet. Zonder opdracht toont het de stand.
- **Stand in v1:** aan als script: `node klanten/crm-db.mjs`, `--import` of `--overstap` (`klanten/crm-db.mjs:138-151`). `[gecontroleerd]`.
- **Wie:** wie op de server de rol eigenaar van de database gebruikt (`klanten/crm-db.mjs:140`); het archief leest alleen die rol (`klanten/crm-db.mjs:60`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importCrm` (`klanten/crm-db.mjs:64-83`).
- **Regels:** klanten alleen met CRM-segment "Klant of partner" of met een koppeling aan een klant in de database (`klanten/crm-db.mjs:69`); contactpersonen alleen van die klanten (`klanten/crm-db.mjs:71`); alle projecten en contracten (`klanten/crm-db.mjs:73-74`); alleen pagina's uit het archief zonder fout en met velden (`klanten/crm-db.mjs:67-68`); opnieuw draaien mag, een pagina die na de import in de database is bewerkt blijft staan (`klanten/crm-db.mjs:61-62`, `klanten/crm-db.mjs:76-78`); de uitkomst is een telling per soort plus het aantal behouden (`klanten/crm-db.mjs:72`, `klanten/crm-db.mjs:79`); `--overstap` zet daarna `crm.postgres` aan (`klanten/crm-db.mjs:144`). De ids van de vier bronnen staan letterlijk in het bestand, omdat een import uit `koppeling.mjs` een kring zou maken (`klanten/crm-db.mjs:10`, `klanten/crm-db.mjs:16-18`).
- **Gegevens:** leest `notion_archief` (`migraties/1211-notion-archief.sql:6`), `externe_ref`; schrijft `crm_pagina` (`migraties/1216-crm.sql:8-17`), `feature_flag`.
- **Toets:** `klanten/toets-crm.mjs:17` (ids gelijk), `klanten/toets-crm.mjs:39-86`.
- **Zekerheid:** `[gecontroleerd]`. Of en wanneer de overstap in productie draaide, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importCrm`, `CRM_VLAG` | `klanten/crm-db.mjs:64`, `klanten/crm-db.mjs:15` |
