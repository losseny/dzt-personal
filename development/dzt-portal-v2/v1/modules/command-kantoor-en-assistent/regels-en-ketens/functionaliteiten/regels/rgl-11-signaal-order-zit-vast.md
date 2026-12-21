# RGL-11 Signaal: een order zit vast

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een signaal van het orderoverzicht dat al een aantal werkdagen staat (geen PO, geen akkoord, geen project, geen inkoop, inkoop stil), wordt een rij op Open met een link naar Orders. Bij meer dan vijf orders wordt het één rij.
- **Stand in v1:** aan; regel `order-blokkade` met `werkdagen: 3`, alleen voorstel (`regels/werkstromen.json:44-50`). `[gecontroleerd]`.
- **Wie:** het systeem; het signaal is voor de eigenaar.
- **Schermen:** Open, groep Signalen; link `#orders` (`regels/kern.mjs:133-135`).
- **Routes, functie of taak:** trigger `order_blokkade` (`regels/kern.mjs:128-138`); bron `orders` = `leesOrdersVoorRegels(db, EIGENAAR, harvest)` (`server.mjs:2287`, `orders/orders.mjs:133`).
- **Regels:**
  - Veld `werkdagen`: geheel 1 tot 30, verplicht (`regels/kern.mjs:129`). Nooit een melding (`regels/kern.mjs:129`).
  - Een signaal telt als `dagen >= werkdagen` (`regels/kern.mjs:132`).
  - Meer dan `ORDERS_MAX` (5): één rij `orders:<hash>` (`regels/kern.mjs:133`, `regels/kern.mjs:140`). Anders per order de sleutel `order:<id>:<codes>`: een nieuw signaal opent een nieuwe rij en de oude gaat dicht (`regels/kern.mjs:126-127`, `regels/kern.mjs:135`).
- **Gegevens:** via `leesOrdersVoorRegels` (module Orders, niet gelezen).
- **Toets:** `orders/toets.mjs:99-114`, `orders/toets.mjs:1087`.
- **Zekerheid:** `[gecontroleerd]` voor de trigger; de leeftijd van een signaal komt uit `orders/orders.mjs` `[onbekend]` in deze module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `TRIGGERS.order_blokkade`, `ORDERS_MAX` | `regels/kern.mjs:128`, `regels/kern.mjs:140` |
