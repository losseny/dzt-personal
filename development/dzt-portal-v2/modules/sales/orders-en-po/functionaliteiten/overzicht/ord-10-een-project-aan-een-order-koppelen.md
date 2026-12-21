# ORD-10 Een project aan een order koppelen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een order zonder project kiest de eigenaar een bestaand actief project van dezelfde klant.
- **Stand in v1:** aan (`orders/orders.mjs:374-385`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, nooit het agent-account (`orders/orders.mjs:375`, `orders/orders.mjs:264`).
- **Schermen:** de keuzelijst Kies project in het veld Project van de details, met een bevestiging "Dit is hier niet terug te draaien"; zonder projecten bij de klant de tekst "Geen project bij deze klant" (`orders/scherm.js:69-74`, `orders/scherm.js:114`).
- **Routes, functie of taak:** `POST /api/orders/:id/project` (`orders/orders.mjs:374-385`).
- **Regels:**
  - `row_version` en vergrendeling zoals ORD-09 (`orders/orders.mjs:376`, `orders/orders.mjs:266-273`).
  - Er mag nog geen project aan de offerte hangen: nooit overschrijven (409) (`orders/orders.mjs:378`).
  - Het project moet van dezelfde klant zijn en actief (409) (`orders/orders.mjs:379-381`).
  - Schrijft `offerte.project_id` en verhoogt `row_version`; audit `order.project` (`orders/orders.mjs:382-383`).
  - Ontkoppelen heeft in deze module geen route; het scherm zegt dat de koppeling "hier niet terug te draaien" is (`orders/scherm.js:71`).
- **Gegevens:** schrijft `offerte`; leest `project`.
- **Toets:** `orders/toets.mjs:485-494`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/orders/:id/project'`, `kiesProject` | `orders/orders.mjs:374`, `orders/scherm.js:69` |
