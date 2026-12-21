# Bedrijf: flags en instellingen

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Geen feature flag: de module leest geen `feature_flag` en roept geen `vlag(...)` aan (`bedrijf/bedrijf.mjs:1-105`).

| Sleutel of constante | Wat het bepaalt | Waarde | Vindplaats |
|---|---|---|---|
| `instelling` sleutel `bedrijf` | De gegevens uit Beheer | gezet in Beheer, module facturen | `bedrijf/bedrijf.mjs:93` |
| `BRON` | De id's van de vijf archiefpagina's of databases die de import leest: bedrijfsprofiel, historische regels, reiskostenregeling, boekhouding, Vendors | vaste id's van 20 november 2026 | `bedrijf/bedrijf.mjs:10-17` (namen niet overgenomen) |
| `LEEG` | De vier onderwerpen die als nog niet vastgelegd worden getoond | vaste lijst | `bedrijf/bedrijf.mjs:18-19` |
| `RUBRIEKEN` | Volgorde en titels van de rubrieken | acht rubrieken | `bedrijf/bedrijf.mjs:86-87` |
| `BEHEER` | De brontekst bij gegevens uit Beheer | vaste tekst | `bedrijf/bedrijf.mjs:9` |
| `EIGENAAR` | Wie het overzicht mag lezen | vast adres | `server.mjs:316` (adres niet overgenomen), meegegeven op `server.mjs:943` |

Op het toestel bewaart het scherm niets (`sales/sales.js:90-101`).
