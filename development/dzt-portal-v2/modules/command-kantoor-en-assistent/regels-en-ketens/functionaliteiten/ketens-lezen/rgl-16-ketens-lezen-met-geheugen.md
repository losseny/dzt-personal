# RGL-16 Ketens lezen met een geheugen van vijf minuten

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle pagina's van de ketens-database (type Keten en Stap) worden gelezen in de vorm van de Notion-API en omgezet naar rijen. De lezing blijft vijf minuten in het geheugen. Na een mislukte lezing komt de vorige terug. Wat net geschreven en teruggelezen is, gaat een minuut voor op een lezing die nog achterloopt.
- **Stand in v1:** aan. Of de bron Notion of PostgreSQL is, hangt af van de flag `ketens.postgres` (RGL-32). `[gecontroleerd]`.
- **Wie:** het systeem; gebruikt door de routes, de rondes, het Kantoor en `scripts/ketens.mjs`.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `leesKetenRijen` (`ketens/routes.mjs:26-39`), `metNet` en `netGeschreven` (`ketens/routes.mjs:44-58`), `vergeetKetens` (`ketens/routes.mjs:59`), `ketensGelezen` (`ketens/routes.mjs:23`), `naarRij` (`ketens/kern.mjs:14-25`); de lezer `leesNotionBron` (`koppeling.mjs:43`, module Geheimen en koppelingen).
- **Regels:**
  - Geheugen `KETENS_MS` = vijf minuten; met `opnieuw` wordt het overgeslagen (`ketens/routes.mjs:19`, `ketens/routes.mjs:27`).
  - Zonder sleutel: `null` (nooit gelezen) (`ketens/routes.mjs:29`).
  - Na een fout: alleen een code in het log en de vorige lezing; het volgende verzoek probeert pas na vijf minuten opnieuw (`ketens/routes.mjs:34-37`).
  - Loopt de lezing achter op wat net geschreven is, dan wordt hij niet bewaard (`ketens/routes.mjs:32`). Een geschreven stand geldt 60 seconden of tot de lezing hem ook ziet (`ketens/routes.mjs:45`, `ketens/routes.mjs:52`).
  - `naarRij`: alleen pagina's met Type `Keten` of `Stap` die niet in de prullenbak of gearchiveerd zijn; velden Naam, Status, Domein, Stapnr, Kind, Eigenaar, Deadline, Checkdatum, Laatste beweging, Volgende actie, Gmail Thread ID, Afgevinkt, Hoort bij, Project; id zonder streepjes (`ketens/kern.mjs:14-25`).
  - De database-id staat als `KETENS_BRON` in `ketens/routes.mjs:18` en nog eens als `KETENS` in `ketens/ketens-db.mjs:15`; de toets houdt ze gelijk (`ketens/toets-db.mjs:16`).
  - Het geheugen staat in het proces (`ketens/routes.mjs:21`, `ketens/routes.mjs:44`).
- **Gegevens:** via `haal`: Notion of `crm_pagina` (RGL-32).
- **Toets:** `ketens/toets.mjs:62` (paginering, 429, geen halve lezing, vijf minuten), `ketens/toets.mjs:80`, `ketens/toets.mjs:159`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesKetenRijen`, `metNet`, `netGeschreven`, `vergeetKetens` | `ketens/routes.mjs:26`, `ketens/routes.mjs:46`, `ketens/routes.mjs:45`, `ketens/routes.mjs:59` |
| `naarRij` | `ketens/kern.mjs:14` |
