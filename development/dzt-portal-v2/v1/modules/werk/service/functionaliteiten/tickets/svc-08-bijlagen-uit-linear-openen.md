# SVC-08 Bijlagen uit Linear openen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bestand dat bij een item uit Linear hoorde, openen vanuit het portaal. Het ophalen zelf staat in SVC-55.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** wie het item mag zien; anders 404 (`werk/routes.mjs:420`).
- **Schermen:** het blok Bijlagen en de links in omschrijving en werklog van het ticketdetail (`werk/scherm.js:1049-1050`, `werk/scherm.js:222`).
- **Routes, functie of taak:** `GET /api/werk/:id/bijlage?b=` (`werk/routes.mjs:419-432`).
- **Regels:** alleen een bestand dat bij dit item hoort en binnen is; anders 404 (`werk/routes.mjs:423-425`). De browser toont alleen PNG, JPEG, GIF, WebP en PDF; al het andere wordt een download (`werk/routes.mjs:28`, `werk/routes.mjs:427-431`). Een mail uit Linear krijgt `.eml` (`werk/routes.mjs:426-427`). Wat nog niet binnen is, houdt de link naar Linear (`werk/routes.mjs:333-335`).
- **Gegevens:** leest `werkbijlage`, `werkbijlage_item`.
- **Toets:** `werk/toets.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werk/:id/bijlage'`, `TOONBAAR` | `werk/routes.mjs:419`, `werk/routes.mjs:28` |
| `linksOm` | `werk/kern.mjs:314` |
