# ORD-16 Maak inkooptaken met de knop

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een order met akkoord en project waar het akkoord geen inkooptaken maakte (bijvoorbeeld een order van voor de regel), maakt de eigenaar ze met één klik. Dezelfde functie als ORD-15.
- **Stand in v1:** aan (`orders/orders.mjs:389-399`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, niet het agent-account (`orders/orders.mjs:388`, `orders/orders.mjs:390`).
- **Schermen:** de knop Maak inkooptaken onder Let op, alleen bij een offerte op akkoord met het signaal `geen_inkoop`; een melding met het aantal gemaakte taken (`orders/scherm.js:123-128`).
- **Routes, functie of taak:** `POST /api/orders/:id/inkooptaken` (`orders/orders.mjs:389-399`) roept `maakInkooptaken` aan (`orders/inkooptaken.mjs:71`).
- **Regels:**
  - Onbekende offerte 404 (`orders/orders.mjs:391`).
  - Elke code van `maakInkooptaken` geeft 409 met een Nederlandse tekst; `al_gemaakt` zegt dat een weggehaalde taak niet terugkomt, `partner` en `heeft_inkoop` verwijzen naar + Taak (`orders/orders.mjs:393-397`).
  - Het scherm stuurt een Idempotency-Key per knop mee (`orders/scherm.js:124-126`).
- **Gegevens:** zoals ORD-15.
- **Toets:** `orders/toets.mjs:918-1082` (knop alleen de eigenaar).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/orders/:id/inkooptaken'`, de knop | `orders/orders.mjs:389`, `orders/scherm.js:124` |
