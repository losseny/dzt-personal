# OFF-08 Het eigen concept via de teamkoppeling

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie via Claude (de teamkoppeling) een concept opstelde, kan zijn eigen concepten opvragen, één lezen zoals hij hem opstelde, de PDF
  ophalen en hem opnieuw opstellen onder hetzelfde nummer.
- **Stand in v1:** aan (`sales.mjs:1117-1144`, `sales.mjs:452-462`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:1118`, `sales.mjs:1124`, `sales.mjs:1131`) en alleen de maker: de audit `offerte.aangemaakt` met
  hem als actor bij een concept dat geen import is (`EIGEN_CONCEPT`, `webofferte/webofferte.mjs:181`; `sales.mjs:455-456`).
- **Schermen:** geen scherm in deze module; de tools `offerte_lezen` en `offerte_opstellen` in `urenmcp/mcp.mjs` (module `uren-mcp`).
- **Routes, functie of taak:** `GET /api/conceptoffertes` (`sales.mjs:1123`), `GET /api/conceptoffertes/:id` (`sales.mjs:1130`),
  `GET /api/conceptoffertes/:id/pdf` (`sales.mjs:1117`); opnieuw opstellen via `POST /api/offerteconcept` met `vervangt` en `row_version`
  (`sales.mjs:940`, `sales.mjs:452`).
- **Regels:** de lijst geeft hooguit vijftig, nieuwste eerst (`sales.mjs:1125-1126`). Het lezen geeft regels, totalen, opmerkingen zonder de
  standaardtekst, waarschuwingen, een veld met wat de eigenaar naleest (de `open_punten`, `sales.mjs:1142`), de controle en de onderdelen als geraamte, zonder inkoop of
  marge; zonder `tarief.lezen` staat bij een verboden term alleen dat er iets gevonden is (`sales.mjs:1133-1143`). De PDF alleen zolang de
  offerte concept is (`sales.mjs:1119-1121`). Vervangen: alleen de maker, nog concept, geen import, dezelfde klant en de `row_version` die hij
  las, anders 404 of 409 (`sales.mjs:453-459`); Nog uitzoeken begint dan opnieuw (`sales.mjs:951`). `GET /api/conceptoffertes` staat in
  `PORTAAL_PAD` (`server.mjs:267`).
- **Gegevens:** leest `offerte`, `klant`, `audit_event`.
- **Toets:** `urenmcp/toets.mjs:481` (de PDF-link op het portaal) `[onbekend]` wat de rest van die toets dekt.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/conceptoffertes'`, `'GET /api/conceptoffertes/:id'`, `'GET /api/conceptoffertes/:id/pdf'` | `sales.mjs:1123`, `sales.mjs:1130`, `sales.mjs:1117` |
| `eigenVervangen`, `EIGEN_CONCEPT` | `sales.mjs:452`, `webofferte/webofferte.mjs:181` |
