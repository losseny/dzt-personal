# ORD-08 Eén offerte lezen voor de PO-koppeling

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `?offerte=<id>` geeft de route één offerte met id, nummer, status, `row_version` en klant, ook als het nog geen order is. Bedoeld voor de MCP-tool `order_po_koppelen`, die de `row_version` nodig heeft.
- **Stand in v1:** aan (`orders/orders.mjs:277-284`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** geen scherm; gebruikt door `order_po_koppelen` en `offerte_akkoord` in `mcp-tools.mjs:366`, `mcp-tools.mjs:379`.
- **Routes, functie of taak:** `GET /api/orders?offerte=<id>` (`orders/orders.mjs:278-284`).
- **Regels:** de id moet een geldige id zijn, anders 400; onbekend geeft 404 (`orders/orders.mjs:279-282`). Geen filter op status of demoklant (`orders/orders.mjs:281`).
- **Gegevens:** leest `offerte`, `klant`.
- **Toets:** `orders/toets.mjs:418-423`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak `q.has('offerte')` | `orders/orders.mjs:278` |
