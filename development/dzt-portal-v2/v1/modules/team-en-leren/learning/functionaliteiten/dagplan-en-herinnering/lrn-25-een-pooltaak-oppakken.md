# LRN-25 Een taak uit de stagepool oppakken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** heeft de stagiair 's middags geen eigen werk, dan staat de bovenste taak uit de stagepool op zijn plan en de rest eronder. Met Pak op komt de taak op zijn naam in Service.
- **Stand in v1:** aan voor wie een dagplan heeft `[gecontroleerd]`.
- **Wie:** de stagiair zelf, niet de agent (`learning/routes.mjs:661`).
- **Schermen:** de kaart Vandaag, blok Ook in de stagepool (`learning.js:418-422`, `learning.js:449`).
- **Routes, functie of taak:** `POST /api/learning` met `pakop` (`learning/routes.mjs:658-664`); `pakOp` en `poolVoor` in `werk/stagepool.mjs` (module Service).
- **Regels:** het verzoek heeft alleen `id`; de stagiair moet een dagplan hebben (`learning/routes.mjs:660-661`). De bovenste pooltaak komt alleen als er geen klus vandaag af is, de begeleider de middag niet vulde en er geen ticket staat (`learning/dagplan.mjs:130-133`). Wat `pakOp` verder controleert, staat in `werk/stagepool.mjs` en is niet gelezen `[onbekend]`.
- **Gegevens:** via `werk/stagepool.mjs` (niet gelezen).
- **Toets:** `werk/toets-stagepool.mjs` (module Service), niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor het deel in Learning.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'pakop'` | `learning/routes.mjs:658` |
| `poolVoor` in het plan | `learning/dagplan.mjs:130` |
| `poolRij` | `learning.js:418` |
