# ASS-35 Orders lezen, een PO koppelen en een offerte op akkoord

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest het orderoverzicht, hangt een PO-nummer van de klant aan een offerte en zet een verstuurde offerte op akkoord, de laatste twee alleen op het woord van de eigenaar in het gesprek.
- **Stand in v1:** alleen lokaal (`sales: true`, `mcp.mjs:274`, `mcp-tools.mjs:337-339`); de routes staan sinds 18 december 2026 niet meer in `AGENT_ROUTES` (`server.mjs:386-387`). `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `orders_lezen` (`mcp-tools.mjs:340-356`; `GET /api/orders`), `order_po_koppelen` (`mcp-tools.mjs:358-370`; `GET /api/orders?offerte=`, `POST /api/orders/:id/po`), `offerte_akkoord` (`mcp-tools.mjs:372-390`; `GET /api/orders?offerte=`, `POST /api/offertes/:id/status`).
- **Regels:**
  - `orders_lezen` met `alles` ook de betaalde orders, met `offertes` ook de lopende offertes (`mcp-tools.mjs:347-349`).
  - `order_po_koppelen` en `offerte_akkoord` lezen eerst de `row_version`; niet te lezen geeft een fout (`mcp-tools.mjs:366-367`, `mcp-tools.mjs:379-380`). PO-nummer 1 tot 60 tekens, datum als 20JJ-MM-DD, Gmail-gesprek als hex (`mcp-tools.mjs:363-364`).
  - `offerte_akkoord` alleen vanaf `verstuurd`; al akkoord of een andere stand geeft een fout zonder wijziging; `bewijs` 3 tot 200 tekens (`mcp-tools.mjs:377`, `mcp-tools.mjs:381-383`). Het antwoord meldt het nieuwe project, het aantal conceptfacturen en de uitzondering van een Care-offerte (`mcp-tools.mjs:384-389`). In de beschrijving staat een voorbeeld met een klantnaam (`mcp-tools.mjs:374`, naam niet overgenomen).
- **Gegevens:** via de routes van Orders en Offertes.
- **Toets:** `scherm/toets.mjs:272` (orders), `scherm/toets.mjs:289` (offerte_akkoord), `scherm/toets.mjs:301-311` (de koppeling op afstand mag deze paden niet).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `orders_lezen`, `order_po_koppelen`, `offerte_akkoord`, `SALES_TOOLS` | `mcp-tools.mjs:340`, `mcp-tools.mjs:358`, `mcp-tools.mjs:372`, `mcp-tools.mjs:57` |
