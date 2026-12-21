# RGL-32 Ketens en stappen in PostgreSQL

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** al het verkeer van de ketens loopt via één `haal` in de vorm van de Notion-API. Met de flag aan beantwoordt `maakKetenHaal` de query, een pagina lezen, velden bijwerken en een pagina maken uit `crm_pagina`; al het andere gaat door naar Notion. De ketencode blijft gelijk.
- **Stand in v1:** achter de flag `ketens.postgres` (beginwaarde false, `migraties/1217-ketens-postgres.sql:7-9`); aan na de overstap (RGL-33). Het commentaar zegt dat PostgreSQL sinds 18 november 2026 de bron is (`ketens/routes.mjs:3`); de stand in productie is `[onbekend]`. `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakKetenHaal` (`ketens/ketens-db.mjs:31-62`), `normaal` (`ketens/ketens-db.mjs:23-28`); in de server `ketenHaal` en de ketenconfiguratie (`server.mjs:1731-1737`).
- **Regels:**
  - Alleen adressen op `api.notion.com` met de flag aan; anders de echte fetch (`ketens/ketens-db.mjs:33`). De flag wordt per aanroep gelezen (`ketens/ketens-db.mjs:31`).
  - Query op de ketens-database: zonder filter en zonder cursor, anders 400 `niet_ondersteund`; alle rijen die niet `weg` zijn in één antwoord (`ketens/ketens-db.mjs:37-41`).
  - Pagina lezen of bijwerken (alleen `properties`): bij een rij die geen keten of stap is gaat het verzoek door naar Notion (`ketens/ketens-db.mjs:42-53`).
  - Pagina maken met de ketens-database als ouder: een nieuwe uuid (`ketens/ketens-db.mjs:54-59`).
  - Weghalen bestaat niet (commentaar `ketens/ketens-db.mjs:8`).
  - In de server: zonder Notion-sleutels en met de flag aan bij de start wordt de sleutel de plaatshouder `in-postgres`, zodat afvinken en de rondes doorgaan (`server.mjs:1732-1737`). Deze stand van de flag wordt één keer bij de start gelezen (`server.mjs:1735`).
- **Gegevens:** leest en schrijft `crm_pagina` (bron = de ketens-database).
- **Toets:** `ketens/toets-db.mjs:36-89`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakKetenHaal`, `normaal`, `KETENS_VLAG` | `ketens/ketens-db.mjs:31`, `ketens/ketens-db.mjs:23`, `ketens/ketens-db.mjs:14` |
| De ketenconfiguratie | `server.mjs:1729-1737` |
