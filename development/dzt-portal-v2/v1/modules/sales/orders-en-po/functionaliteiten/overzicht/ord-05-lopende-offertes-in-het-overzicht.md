# ORD-05 Lopende offertes in het overzicht

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `?offertes=1` geeft het overzicht ook de offertes die nog geen order zijn (concept of verstuurd), met dezelfde keten en twee eigen signalen: verlopen en verstuurd zonder PO.
- **Stand in v1:** aan (`orders/orders.mjs:243-244`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** de tab Offertes in Orders (`orders/scherm.js:17`, `orders/scherm.js:25`); het scherm vraagt altijd `?alles=1&offertes=1` (`orders/scherm.js:30`).
- **Routes, functie of taak:** `GET /api/orders?offertes=1` (`orders/orders.mjs:287`, `orders/orders.mjs:244`); signalen in `orderSignalen` (`orders/orders.mjs:86-97`).
- **Regels:**
  - Alleen offertes die de laatste `OFFERTE_DAGEN` (180) dagen zijn gemaakt (`orders/orders.mjs:45`, `orders/orders.mjs:244`).
  - Zo'n offerte krijgt `soort: 'offerte'` en status `offerte` (`orders/orders.mjs:320`, `orders/orders.mjs:326`, `orders/orders.mjs:336`).
  - `offerte_verlopen`: `geldig_tot` ligt voor vandaag; leeftijd in werkdagen sinds die datum (`orders/orders.mjs:90`).
  - `offerte_zonder_po`: status `verstuurd`, geen PO, `OFFERTE_ZONDER_PO_DAGEN` (14) kalenderdagen na het uitgeven van de lopende versie; leeftijd in werkdagen sinds versturen (`orders/orders.mjs:36`, `orders/orders.mjs:91-95`).
  - Alleen één van beide; verlopen gaat voor (`orders/orders.mjs:90-96`).
- **Gegevens:** leest `offerte`, `offerte_versie`.
- **Toets:** `orders/toets.mjs:209-214` (puur), `orders/toets.mjs:872-887` (uit de database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De voorwaarde `$1::boolean` in `LEES`, de tak `o.soort === 'offerte'` | `orders/orders.mjs:244`, `orders/orders.mjs:88` |
