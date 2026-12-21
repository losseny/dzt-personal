# RGL-14 De regels en hun treffers lezen

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een overzicht van de regels met per regel het aantal treffers per stand en de laatste treffer, de fouten in de definitie en de treffers die open of in de schaduw staan. Bedoeld voor Claude en een latere standpagina (commentaar `regels/routes.mjs:103`).
- **Stand in v1:** aan; geeft ook terug of de flag `regels` aan staat (`regels/routes.mjs:111`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, nooit de agent; anders 404 (`regels/routes.mjs:101`, `regels/routes.mjs:105`).
- **Schermen:** geen scherm in de gelezen code; alleen de route.
- **Routes, functie of taak:** `GET /api/regels` (`regels/routes.mjs:104-114`).
- **Regels:**
  - Een onleesbaar bestand geeft geen regels en de fout als code (`regels/routes.mjs:107`).
  - `treffers` telt per stand; `laatst` is de hoogste `laatst_op`; `open` geeft de rijen met stand `open` of `schaduw` (`regels/routes.mjs:108-113`).
- **Gegevens:** leest `regel_treffer`, `feature_flag`, `regels/werkstromen.json`.
- **Toets:** `regels/toets.mjs:202`.
- **Zekerheid:** `[gecontroleerd]`. Of een MCP-tool deze route gebruikt: in `inventaris/mcp-tools.md` staat er geen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/regels'` | `regels/routes.mjs:104` |
