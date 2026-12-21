# ORD-07 PO zonder order

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van PO's die de automaat (ORD-20) vond maar die aan geen order hangen, zodat ze niet uit beeld raken.
- **Stand in v1:** aan (`orders/orders.mjs:287`, `orders/orders.mjs:345-346`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** het blok PO zonder order onder de tab Lopend, met de hint "importeer estimate … onder Offertes" bij een Harvest-offerte of "koppel met de hand" (`orders/scherm.js:160-164`).
- **Routes, functie of taak:** `GET /api/orders`, veld `po_zonder_order`; de query `LOS` (`orders/orders.mjs:255-261`).
- **Regels:**
  - Een rij van `po_order` met een PO-nummer, zonder geldige offerte (niet afgewezen of vervallen) van de juiste bron en met een nummer dat nog niet met de hand aan een offerte hangt (`orders/orders.mjs:257-260`).
  - Per PO-nummer de nieuwste rij; de nieuwste 50 (`orders/orders.mjs:257`, `orders/orders.mjs:261`).
  - Per rij: PO-nummer, klant, bedrag, offertenummer, of het een Harvest-offerte is, de code van de automaat en de datum (`orders/orders.mjs:345-346`).
- **Gegevens:** leest `po_order`, `offerte`.
- **Toets:** `orders/toets.mjs:539-552`, `orders/toets.mjs:889-902`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `LOS`, het blok in het scherm | `orders/orders.mjs:257`, `orders/scherm.js:160` |
