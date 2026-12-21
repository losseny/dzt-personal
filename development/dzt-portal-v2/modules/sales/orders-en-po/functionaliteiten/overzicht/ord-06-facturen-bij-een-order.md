# ORD-06 Facturen bij een order: DZT en Harvest

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per order de facturen uit het portaal en uit Harvest, met nummer, status, termijn en bedrag excl. btw, als lijst en als telling voor de status en de keten.
- **Stand in v1:** aan; de Harvest-facturen alleen als de server een Harvest-lezer meegeeft (`orders/orders.mjs:288-289`, `server.mjs:941`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** het veld Factuur in de details: een DZT-factuur als link naar `#factuur/<id>`, een Harvest-factuur met "(Harvest)" en "Harvest niet gelezen" (`orders/scherm.js:76-84`, `orders/scherm.js:121`).
- **Routes, functie of taak:** `GET /api/orders` (`orders/orders.mjs:285-319`); de query `FACTUREN` (`orders/orders.mjs:248-253`); `harvestFacturen` (`orders/orders.mjs:182-192`).
- **Regels:**
  - DZT-facturen: soort `factuur`, niet geannuleerd, niet volledig gecrediteerd; status `betaald`, `concept`, `verstuurd` of `uitgegeven`; bedrag uit de snapshot, anders de som van de regels (`orders/orders.mjs:248-253`).
  - Harvest: één keer per verzoek de lezer van de server; niet binnen `HARVEST_WACHT_MS` (5000 ms), een fout of een lege lijst geeft `harvest: 'niet gelezen'` en nooit een fout (`orders/orders.mjs:47`, `orders/orders.mjs:285-289`). De lezer is `harvestUitArchief` (het eigen archief `harvest_factuur`) (`server.mjs:1753-1757`, `harvest.mjs:211-219`).
  - Een Harvest-factuur hoort bij de order als het de factuur is die de PO-automaat vastlegde (`po_order.factuur_id`), of als `purchase_order` na normaliseren gelijk is aan het PO-nummer bij dezelfde Harvest-klant (`klant.harvest_id`). Zonder Harvest-klant geen match op PO-nummer (`orders/orders.mjs:177-191`, `orders/orders.mjs:175`).
  - Statussen uit Harvest: `draft` concept, `paid` betaald, `closed` afgeboekt, de rest uitgegeven; een andere valuta dan EUR staat erbij en telt niet in bedragen (`orders/orders.mjs:176`, `orders/orders.mjs:189-190`).
  - Eén Harvest-factuur telt bij hooguit één order: past hij op PO-nummer bij meer orders of is hij al via de automaat aan een order vast, dan nergens via PO-nummer (signaal `factuur_dubbel`) (`orders/orders.mjs:299-304`, `orders/orders.mjs:314`).
  - Een afgeboekte Harvest-factuur staat in de lijst maar telt niet (`orders/orders.mjs:314`).
- **Gegevens:** leest `factuur`, `factuur_regel`, `factuur_mail`, `po_order`, `klant`; via de lezer `harvest_factuur`.
- **Toets:** `orders/toets.mjs:181-195` (puur), `orders/toets.mjs:780-858` (met een nep-lezer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `harvestFacturen`, `poNorm`, `HARVEST_ST`, `FACTUREN` | `orders/orders.mjs:182`, `orders/orders.mjs:175`, `orders/orders.mjs:176`, `orders/orders.mjs:248` |
| De lezer in de server | `server.mjs:1757`, `harvest.mjs:211` |
