# ORD-14 Orders via de lokale MCP

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude kan het orderoverzicht lezen (`orders_lezen`) en een PO aan een offerte hangen (`order_po_koppelen`) als de eigenaar zegt welke PO bij welke offerte hoort.
- **Stand in v1:** alleen in de lokale stdio-MCP van de eigenaar (`mcp.mjs:274`, `sales: true`; `mcp-tools.mjs:57`, `mcp-tools.mjs:336-339`). Niet via de koppeling op afstand: `AGENT_ROUTES` kent de routes sinds 18 december 2026 niet meer (`server.mjs:386-387`). `[gecontroleerd]`.
- **Wie:** de eigenaar, lokaal.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tool `orders_lezen` op `GET /api/orders` met `alles` en `offertes` (`mcp-tools.mjs:340-356`); tool `order_po_koppelen` op `GET /api/orders?offerte=` en `POST /api/orders/:id/po` (`mcp-tools.mjs:358-370`).
- **Regels:**
  - `orders_lezen` geeft per order een kleinere vorm: offerte-id, nummer, titel, klant, status, PO, project, inkoop, facturen, keten (alleen code en stand), huidige stap, volgende stap en signalen, plus `po_zonder_order` (`mcp-tools.mjs:350-355`).
  - `order_po_koppelen`: PO-nummer 1 tot 60 tekens, datum `20JJ-MM-DD`, Gmail-thread-id hex; nooit wissen (de tool heeft geen leeg nummer) (`mcp-tools.mjs:362-363`). De beschrijving van de tool zegt: alleen als de eigenaar het in het gesprek zegt, nooit op een gok (`mcp-tools.mjs:359-361`).
- **Gegevens:** via de routes.
- **Toets:** `orders/toets.mjs:414-417` (de agent kent de routes niet).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SALES_TOOLS`, `orders_lezen`, `order_po_koppelen` | `mcp-tools.mjs:57`, `mcp-tools.mjs:340`, `mcp-tools.mjs:358` |
