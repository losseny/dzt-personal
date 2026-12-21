# SAM-04 Het contract tussen frontend en backend

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één document dat zegt wat een scherm van de server mag verwachten: algemene regels, de velden van `GET /api/ik`, statische paden en een paragraaf per route die een scherm van Codex raakt (`docs/FRONTEND_BACKEND_CONTRACT.md:7`, `docs/FRONTEND_BACKEND_CONTRACT.md:46`, `docs/FRONTEND_BACKEND_CONTRACT.md:77`, `docs/FRONTEND_BACKEND_CONTRACT.md:83`).
- **Stand in v1:** het document bestaat (202 regels). Op het meetpunt staan er paragrafen in voor `GET /api/achtergrond` (regel 96), de twee routes van `codexpublicatie` (regel 146), uren per taak (regel 153), het tweede slot van de eigenaar (regel 163), verlof (regel 178) en oude systeemconcepten in Gmail (regel 197). `[gecontroleerd]` dat die koppen er staan; de inhoud van de paragrafen is niet tegen de code gelegd, behalve die van `codexpublicatie`.
- **Wie:** Claude schrijft, Codex leest en vraagt aan (`AGENTS.md:83-87`, `docs/AI_COLLABORATION.md:38-39`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen; een document. Geen code leest het.
- **Regels:** een scherm gebruikt alleen velden die in het contract staan (`AGENTS.md:87`). Bij een backendwijziging die de UI raakt, komt het contract voor de bouw (`docs/AI_COLLABORATION.md:38-39`). `[alleen documentatie]`. De paragraaf over `codexpublicatie` (`docs/FRONTEND_BACKEND_CONTRACT.md:146-151`) komt overeen met `codex/publicatie.mjs:29-46` `[gecontroleerd]`.
- **Gegevens:** geen tabellen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor het bestaan en de koppen; of het contract volledig is voor alle routes die een scherm gebruikt, is `[onbekend]`. Zoeken op `releases` in het document geeft niets.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De paragrafen per route | `docs/FRONTEND_BACKEND_CONTRACT.md:83-202` |
| De regel | `AGENTS.md:83-87` |
