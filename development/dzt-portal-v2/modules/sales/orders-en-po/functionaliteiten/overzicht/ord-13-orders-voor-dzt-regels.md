# ORD-13 Orders voor DZT Regels

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ronde van DZT Regels leest de orders met hun signalen, als de eigenaar, zodat een order die vastzit op Open komt (de regel `order_blokkade` in de module Regels en ketens).
- **Stand in v1:** aan, zolang de taak `regels` draait (`server.mjs:2287-2288`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de server leest als de eigenaar met alleen het recht `cc.eigenaar` (`orders/orders.mjs:135`).
- **Schermen:** geen scherm in deze module; de rij op Open linkt naar `#orders` (`regels/kern.mjs:133-135`).
- **Routes, functie of taak:** functie `leesOrdersVoorRegels` (`orders/orders.mjs:133-137`), aangeroepen door de taak `regels` (`server.mjs:2287-2288`), gelezen door `order_blokkade` (`regels/kern.mjs:128-135`).
- **Regels:**
  - Roept dezelfde route `GET /api/orders` aan met `offertes=1`, dus ook met de signalen van ORD-05 (`orders/orders.mjs:134-135`).
  - Is Harvest bij een order niet gelezen, dan geeft de functie `null`: de regel opent en sluit dan niets (`orders/orders.mjs:130-131`, `orders/orders.mjs:136`, `regels/kern.mjs:131`).
  - Zonder `alles=1`: betaalde orders met binnengekomen inkoop vallen weg (`orders/orders.mjs:344`).
- **Gegevens:** zoals ORD-01.
- **Toets:** `orders/toets.mjs:1085-1155`, `orders/toets.mjs:99-115`.
- **Zekerheid:** `[gecontroleerd]`; de drempel en de grens van `order_blokkade` horen bij de module Regels en ketens.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `leesOrdersVoorRegels`, de aanroep in de server | `orders/orders.mjs:133`, `server.mjs:2287` |
