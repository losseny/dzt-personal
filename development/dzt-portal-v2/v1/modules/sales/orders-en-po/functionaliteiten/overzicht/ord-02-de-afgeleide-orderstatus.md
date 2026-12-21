# ORD-02 De afgeleide orderstatus

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke order krijgt een status die nergens is opgeslagen: `order`, `besteld`, `geleverd`, `gefactureerd` of `betaald`. Daarnaast twee vlaggen: wacht op PO en wacht op akkoord.
- **Stand in v1:** aan (`orders/orders.mjs:331-332`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** de tag bij de offerte in de details van Orders (`orders/scherm.js:13`, `orders/scherm.js:108-109`); de tabs Lopend en Afgerond gebruiken `gefactureerd` en `betaald` (`orders/scherm.js:18`, `orders/scherm.js:22`, `orders/scherm.js:26`).
- **Routes, functie of taak:** functie `orderStatus` (`orders/orders.mjs:63-73`) en `somVan` (`orders/orders.mjs:58-62`), aangeroepen in `GET /api/orders` (`orders/orders.mjs:331-332`).
- **Regels:**
  - De verste wint: betaald voor gefactureerd voor geleverd voor besteld voor order (`orders/orders.mjs:52`, `orders/orders.mjs:68-71`).
  - Betaald: alle meegetelde facturen betaald; gefactureerd: alle uitgegeven. Is het nettobedrag van de offerte bekend en staan er bedragen op de facturen, dan pas als de som het nettobedrag haalt; een termijnfactuur is dus niet de hele order (`orders/orders.mjs:65-69`).
  - Geleverd: alle inkoopregels binnen; besteld: minstens één regel op 3 (besteld) of hoger (`orders/orders.mjs:70-71`, `orders/orders.mjs:332`).
  - `somVan` telt geen concept, geen afgeboekte factuur en geen factuur in een andere valuta; een bedrag met decimalen wordt afgerond (`orders/orders.mjs:57-61`).
  - Wacht op PO: akkoord zonder PO. Wacht op akkoord: een PO zonder akkoord (`orders/orders.mjs:72`).
  - Een lopende offerte die nog geen order is, krijgt status `offerte` (`orders/orders.mjs:336`; zie ORD-05).
  - Een factuur telt niet als hij geannuleerd is, van soort anders dan `factuur`, of volledig gecrediteerd (`orders/orders.mjs:225-229`, `orders/orders.mjs:247-252`).
  - Hangt er een Harvest-factuur aan de order, dan tellen de conceptfacturen in Command niet mee; uitgegeven DZT-facturen altijd (`orders/orders.mjs:316-319`).
- **Gegevens:** leest `factuur`, `factuur_mail`, `projectstap`, `werkitem`; de Harvest-facturen uit het archief (ORD-06).
- **Toets:** `orders/toets.mjs:21-39` (puur), `orders/toets.mjs:495-537` (uit de database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `orderStatus`, `somVan`, `centVan` | `orders/orders.mjs:63`, `orders/orders.mjs:58`, `orders/orders.mjs:57` |
| De telling van facturen per order | `orders/orders.mjs:313-319` |
