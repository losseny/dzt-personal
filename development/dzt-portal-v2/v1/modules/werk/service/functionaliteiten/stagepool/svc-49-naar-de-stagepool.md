# SVC-49 Naar de stagepool

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het team zet een ticket in de stagepool met "klaar als", een tijd en een niveau: het wordt van niemand en Backlog; wie het erin zette, is de aanvrager. De pool staat als filter op Tickets.
- **Stand in v1:** achter `werk`, `werk.schrijver` en `werk.stagepool`, beginwaarde true (`werk/stagepool.mjs:19`, `migraties/1137-stagepool.sql:27-28`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, anders 404 (`werk/routes.mjs:462`).
- **Schermen:** Naar stagepool en Stagepool aanpassen in het detail, met het blad (`werk/scherm.js:1500-1509`); het filter Stagepool op Tickets (`werk/scherm.js:470-471`, `werk/scherm.js:488`).
- **Routes, functie of taak:** `POST /api/werk/:id/stagepool` (`werk/routes.mjs:460-473`); de lijst is `GET /api/werk?filter=pool` (`werk/routes.mjs:270`).
- **Regels:** niet op een afgesloten item (`werk/routes.mjs:463`). Klaar als 5 tot 1000 tekens, tijd 15 tot 480 minuten, niveau starter of gevorderd (`werk/routes.mjs:464-466`, `werk/stagepool.mjs:14`). Met `row_version` (`werk/routes.mjs:461`). Opnieuw in de pool zetten mag; de melding na 30 dagen gaat dan opnieuw (`werk/routes.mjs:458`, `werk/routes.mjs:467`). Een gebeurtenis "in de stagepool gezet" en audit `werkitem.pool_erin` (`werk/routes.mjs:469-471`).
- **Gegevens:** schrijft `werkitem` (`pool_*`, status, toewijzing), `werkbericht`.
- **Toets:** `werk/toets-stagepool.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/stagepool'`, `poolAan`, `NIVEAUS` | `werk/routes.mjs:460`, `werk/stagepool.mjs:19`, `werk/stagepool.mjs:14` |
| `poolKnoppen`, `poolBlad` | `werk/scherm.js:1488`, `werk/scherm.js:1502` |
