# SVC-50 Oppakken en review

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stagiair ziet de pool in zijn dagplan en pakt een taak op met zijn eigen klik; zijn Klaar wordt Review bij de aanvrager, die goedkeurt (Klaar) of teruggeeft met een opmerking.
- **Stand in v1:** als SVC-49. `[gecontroleerd]`.
- **Wie:** oppakken: de stagiair, via Learning; goedkeuren en terug: het team (`werk/scherm.js:1489-1500`).
- **Schermen:** het dagplan in Learning (module Learning); Goedkeuren en Terug in het detail bij Review (`werk/scherm.js:1492-1499`).
- **Routes, functie of taak:** `poolVoor` (`werk/stagepool.mjs:32-38`) en `pakOp` (`werk/stagepool.mjs:41-52`), aangeroepen uit `learning/dagplan.mjs` en `learning/routes.mjs`; Klaar wordt Review in `wijzig()` (`werk/routes.mjs:175-178`); de melding bij Review is de trigger `werkitem_pool_review` (`migraties/1137-stagepool.sql:18-25`).
- **Regels:** de pool voor een stagiair: oudste eerst, alleen zijn niveau, hooguit 10, zonder klantnaam of omschrijving (`werk/stagepool.mjs:28-38`). De eerste 28 dagen na de start alleen starter (`werk/stagepool.mjs:15`, `werk/stagepool.mjs:22-26`). Pak op vergrendelt; was een ander eerder, dan 409 (`werk/stagepool.mjs:43-46`). Opgepakt wordt Te doen op zijn naam, met een gebeurtenis en audit `werkitem.pool_opgepakt` (`werk/stagepool.mjs:47-50`). Een stagiair zet een pooltaak niet op Geannuleerd of Dubbel (`werk/routes.mjs:176-177`). Goedkeuren gaat via het sluitvenster (`werk/scherm.js:1492`); Terug plaatst een opmerking en zet Te doen (`werk/scherm.js:1493-1498`). De aanvrager krijgt een punt in het seizoen als iemand anders hem oppakte en hij 7 dagen Klaar bleef (`migraties/1137-stagepool.sql:66-68`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`, `inbox` (trigger).
- **Toets:** `werk/toets-stagepool.mjs` (dagplan, Pak op, Klaar wordt Review, goedkeuren, het punt).
- **Zekerheid:** `[gecontroleerd]`; de aanroep vanuit Learning is alleen als import gezien.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poolVoor`, `pakOp`, `niveausVoor` | `werk/stagepool.mjs:32`, `werk/stagepool.mjs:41`, `werk/stagepool.mjs:22` |
| trigger `werkitem_pool_review` | `migraties/1137-stagepool.sql:18` |
