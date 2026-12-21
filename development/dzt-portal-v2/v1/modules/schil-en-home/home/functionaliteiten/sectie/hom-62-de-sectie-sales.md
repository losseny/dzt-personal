# HOM-62 De sectie Sales: kansen, offertes en orders

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Vier tegels (Vandaag, Deals, Offertes, Orders) en twee grafieken: de pijplijn per fase en offertes per maand.
- **Stand in v1:** aan (`sectie/sectie.mjs:107-129`). `[gecontroleerd]`.
- **Wie:** Alleen de eigenaar; ieder ander krijgt 404 (`sectie/sectie.mjs:47`).
- **Schermen:** `/#sectie/sales`.
- **Routes, functie of taak:** `GET /api/sectie?naam=sales`; leest intern `GET /api/kansen?open=1`, `GET /api/offertes`, `GET /api/orders` (`sectie/sectie.mjs:108`).
- **Regels:** Vandaag telt de kansen met een sluitdatum voor vandaag (`sectie/sectie.mjs:110`, `sectie/sectie.mjs:117`). Deals telt de open kansen met het aantal in de fasen `Proposal` en `Negotiation` (`sectie/sectie.mjs:111`, `sectie/sectie.mjs:118`). Offertes telt de verstuurde, met `let` als er een verlopen is (`sectie/sectie.mjs:112`, `sectie/sectie.mjs:119-120`). Orders telt rijen van de soort `order`; rood bij het signaal `inkoop_stil`, `let` bij een ander signaal (`sectie/sectie.mjs:109`, `sectie/sectie.mjs:113`, `sectie/sectie.mjs:121-122`). De grafiek per maand gaat over de laatste acht maanden (`sectie/sectie.mjs:32-35`, `sectie/sectie.mjs:126`).
- **Gegevens:** Leest via de routes van Sales; schrijft niets.
- **Toets:** `sectie/toets.mjs:93`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sales()` | `sectie/sectie.mjs:107` |
| `maandenTot`, `maandLabel` | `sectie/sectie.mjs:32`, `sectie/sectie.mjs:36` |
