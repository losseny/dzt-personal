# PDO-43 Neryx leest de documentatie

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een Neryx-box op het netwerk van een klant leest met een eigen sleutel de apparaten van zijn project, zonder login of wachtwoord.
- **Stand in v1:** achter de vlag `neryx.doc`, die uit begint (`neryx/doc.mjs:16`, `neryx/doc.mjs:74`, `migraties/1425-neryx-documentatie.sql:40-43`). `[gecontroleerd]`.
- **Wie:** een box met een geldige sleutel in de kop `x-dzt-neryx` (`neryx/doc.mjs:71-84`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `GET /api/neryx/documentatie`, afgehandeld in `server.mjs` vóór de identiteit (`server.mjs:1474-1481`); `box` en `lees` in `maakNeryxDoc` (`neryx/doc.mjs:67-92`).
- **Regels:** de sleutel is 43 tekens uit `[A-Za-z0-9_-]`; in de database staat alleen de sha256 (`neryx/doc.mjs:73`, `neryx/doc.mjs:75`, `locatie/kern.mjs:58`). Zonder geldige sleutel of met de vlag uit valt het verzoek door alsof de route niet bestaat; een ingetrokken box krijgt 403 (`neryx/doc.mjs:72-78`, `server.mjs:1477-1478`). Hooguit `REM_PER_UUR` (60) verzoeken per box per uur, anders 429; de teller staat in het geheugen van het proces (`neryx/doc.mjs:17`, `neryx/doc.mjs:68`, `neryx/doc.mjs:79-81`). Elk verzoek zet `laatst_gezien` (`neryx/doc.mjs:82`). Een fout van de database geeft 503 (`neryx/doc.mjs:76`). De apparaten zonder soort document of toegang, met hun plek, nooit login of wachtwoord (`neryx/doc.mjs:86-91`).
- **Gegevens:** leest `neryx_box`, `project`, `projectdoc`, `projectdoc_punt`; schrijft `neryx_box.laatst_gezien`.
- **Toets:** `werk/toets-projectdoc.mjs:604`, `werk/toets-projectdoc.mjs:630-633`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakNeryxDoc`, `box`, `lees`, de afhandeling in de server | `neryx/doc.mjs:67`, `neryx/doc.mjs:71`, `neryx/doc.mjs:86`, `server.mjs:1476` |
