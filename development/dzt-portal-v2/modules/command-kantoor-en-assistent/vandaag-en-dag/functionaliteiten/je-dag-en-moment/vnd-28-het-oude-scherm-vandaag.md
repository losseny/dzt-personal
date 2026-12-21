# VND-28 Het oude scherm Vandaag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het scherm met kaarten per zaak (Wat nu) en de acties Concept, Inplannen, Toewijzen en Zoek uit, van vóór Open.
- **Stand in v1:** niet getoond. `toonVandaag` staat in het bestand, maar `#vandaag` toont het startscherm (`app.js:366-368`).
- **Wie:** de eigenaar.
- **Schermen:** geen adres (`app.js:7834`).
- **Routes, functie of taak:** leest `/api/ketens`, `/api/todo` en de werklijst (`app.js:7903`); afvinken via `POST /api/todo` (`app.js:8009-8011`); Doorzetten via `POST /api/doorzetten` (`app.js:8095`).
- **Regels:** niet onderzocht; het scherm wordt niet getoond.
- **Gegevens:** IndexedDB-kopie op het toestel.
- **Toets:** `vandaag/toets.mjs:475` (verversen na terugkomst) `[onbekend]` of dit nog dit scherm toetst.
- **Zekerheid:** `[gecontroleerd]` voor de stand; de inhoud `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonVandaag` | `app.js:7834` |
