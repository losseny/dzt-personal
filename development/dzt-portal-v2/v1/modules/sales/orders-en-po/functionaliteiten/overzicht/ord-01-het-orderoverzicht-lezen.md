# ORD-01 Het orderoverzicht lezen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar krijgt de lijst van orders. Een order is een offerte met status `akkoord` of met een PO van de klant (met de hand of van de automaat) die niet afgewezen of vervallen is. Er is geen ordertabel: alles wordt bij het lezen afgeleid uit offerte, PO, project, inkoopregels en facturen.
- **Stand in v1:** aan; geen flag (`orders/orders.mjs:263-347`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: `cc.eigenaar` en e-mail gelijk aan `EIGENAAR`, anders 404 (`orders/orders.mjs:264`, `orders/orders.mjs:276`). Op het portaal staat de route in `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:291`).
- **Schermen:** het scherm Orders (ORD-11); verder lezen `volgende/volgende.mjs:41`, `sectie/sectie.mjs:108`, `portaal/portaal.js:129`, `salesapp/salesapp.js:345` dezelfde route (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** `GET /api/orders` (`orders/orders.mjs:275-347`), de query `LEES` (`orders/orders.mjs:194-245`). Dezelfde route dient ook ORD-02 tot en met ORD-08.
- **Regels:**
  - Welke offertes: niet van een demoklant, niet `afgewezen` of `vervallen`; verder `akkoord` of een `po_nummer` met de hand of een PO van de automaat (`orders/orders.mjs:243-244`).
  - De PO van de hand gaat voor die van de automaat; zonder eigen datum telt de ontvangst van de automaat-PO (`orders/orders.mjs:306-308`). De stand van de automaat staat er ook naast een PO van de hand (`orders/orders.mjs:309`). Het PO-bedrag komt uit `po_order` met hetzelfde PO-nummer (`orders/orders.mjs:207`, `orders/orders.mjs:310`).
  - Een automaat-PO hoort bij de offerte als `po_order.offerte_bron = 'dzt'` met die offerte-id, of `'harvest'` met de `harvest_estimate_id` van de offerte (`orders/orders.mjs:213-217`).
  - Per order: offerte met nettobedrag (uit `totalen` van `sales.mjs`; een kapotte offerte of een import zonder regels geeft geen bedrag), PO, inkoop per stand, project (met het aantal andere offertes op dat project), de volgende open projecttaak, facturen, Care-contract en de laatste beweging (`orders/orders.mjs:305-335`, `orders/orders.mjs:321-322`, `orders/orders.mjs:209-210`, `orders/orders.mjs:222-224`).
  - De inkoop telt projecttaken en tickets met een `orderstatus` op het project; een taak op `klaar` telt als binnen (5); tickets met soort `taak` of status `geannuleerd` of `dubbel` tellen niet (`orders/orders.mjs:218-221`, `orders/orders.mjs:312`).
  - Zonder project krijgt de order de actieve projecten van dezelfde klant als keuze (`orders/orders.mjs:291-292`, `orders/orders.mjs:328`). Met project de inkooporders van dat project (`orders/orders.mjs:298`, `orders/orders.mjs:326`).
  - Sortering: eerst orders met een signaal, verder op laatste beweging (`orders/orders.mjs:343`, `orders/orders.mjs:245`).
  - Zonder `?alles=1` vallen betaalde orders weg, behalve als de inkoop nog niet binnen is (`orders/orders.mjs:344`).
  - De route schrijft niets (`orders/orders.mjs:20`).
- **Gegevens:** leest `offerte`, `klant`, `project`, `offerte_versie`, `po_order`, `mail_messages`, `mail_threads`, `projectstap`, `projectfase`, `projectstap_relatie`, `werkitem`, `gebruiker`, `factuur`, `factuur_regel`, `factuur_mail`, `care_contract`, `order_inkoop_actie`, `audit_event`, `inkooporder`.
- **Toets:** `orders/toets.mjs:418-556` (order bij akkoord en bij PO, hand voor automaat, status, PO zonder order).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/orders'`, `LEES`, `poort` | `orders/orders.mjs:275`, `orders/orders.mjs:194`, `orders/orders.mjs:264` |
| De inkooporders per project | `inkooporder/inkooporder.mjs:233-239` |
