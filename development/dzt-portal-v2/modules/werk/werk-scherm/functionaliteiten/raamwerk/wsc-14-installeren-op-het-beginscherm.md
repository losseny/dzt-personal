# WSC-14 Installeren op het beginscherm

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de schil is als app op het beginscherm te zetten, met een eigen naam, kleur en iconen; ze neemt dan deel aan het deelmenu van Android (WSC-10).
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen.
- **Schermen:** geen; de browser biedt installeren aan.
- **Routes, functie of taak:** `GET /werk.webmanifest` (`server.mjs:1221`); op `service.` en `projecten.` past de server het manifest aan (`server.mjs:1597-1602`); de link in de pagina (`werk/werk.html:4`).
- **Regels:**
  - Het manifest: naam en korte naam "DZT Support", `id`, `start_url` en `scope` `/werk`, `standalone`, iconen van 192 en 512 px, `share_target` met GET naar `/werk` (`werk/werk.webmanifest:2-20`).
  - Op `service.` en `projecten.` worden `id`, `start_url`, `scope` en de actie van Delen `/`, zodat bestaande installaties op `service.` dezelfde app blijven (`server.mjs:1597-1601`).
  - De naam op een iPhone is "DZT Support" (`werk/werk.html:4`); de titel van de pagina is "DZT Service" (`werk/werk.html:5`).
- **Gegevens:** geen.
- **Toets:** `werk/toets.mjs:967-980`; `werk/toets-offline.mjs:195-198`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het manifest | `werk/werk.webmanifest:1` |
| Het manifest per host | `server.mjs:1599` |
