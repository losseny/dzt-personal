# ORD-19 Een automatische inkoopstatus ongedaan maken

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Orders toont de laatste automatische wissel van de inkoopstatus die nog geldt ("vanzelf op besteld gezet" of in de schaduw "zou op besteld gaan"); de eigenaar zet een gedane wissel met Ongedaan terug.
- **Stand in v1:** aan; heeft alleen effect op een wissel met stand `gedaan`; die komen er alleen als `orders.inkoopstatus` op `aan` staat (beginwaarde `schaduw`) (`orders/orders.mjs:407`, `migraties/1157-orders-inkoopstatus.sql:19`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, niet het agent-account (`orders/orders.mjs:402-404`).
- **Schermen:** de regel onder Inkoop in de details met de knop Ongedaan en een bevestiging met de doelstand (`orders/scherm.js:91-103`, `orders/scherm.js:118`).
- **Routes, functie of taak:** `POST /api/orderinkoop/:id/ongedaan` (`orders/orders.mjs:403-417`); het lezen van de wissel in `LEES` (`orders/orders.mjs:230-233`, `orders/orders.mjs:334`).
- **Regels:**
  - Getoond: de nieuwste wissel van de offerte die gedaan is en waarvan de regel nog op `naar` staat, of die in de schaduw staat zonder code en waarvan de regel nog lager staat en niet klaar is (`orders/orders.mjs:231-233`).
  - Ongedaan: alleen een wissel met stand `gedaan` (anders 409); niet in een afgerond project; alleen als de regel nog op `naar` staat (`orders/orders.mjs:406-410`).
  - Zet `orderstatus` terug naar `van`, met `gewijzigd`, `nog_naar_notion` en `row_version`; `project.row_version` omhoog; teruggelezen; de wissel krijgt stand `ongedaan`; audit `order.inkoop_ongedaan` (`orders/orders.mjs:411-415`).
  - Een ongedane wissel telt mee voor de daglimiet van de automaat (`orders/inkoopstatus.mjs:96-97`).
  - Het scherm stuurt een Idempotency-Key per knop mee (`orders/scherm.js:94`, `orders/scherm.js:100`).
- **Gegevens:** leest en schrijft `order_inkoop_actie`, `projectstap`, `project`; schrijft `audit_event`.
- **Toets:** `orders/toets.mjs:748-766`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/orderinkoop/:id/ongedaan'`, `vanzelf` | `orders/orders.mjs:403`, `orders/scherm.js:92` |
