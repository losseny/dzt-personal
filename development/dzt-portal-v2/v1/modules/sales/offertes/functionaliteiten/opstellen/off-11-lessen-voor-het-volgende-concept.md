# OFF-11 Lessen voor het volgende concept

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** korte lessen die iemand zelf vastlegt, zoals een vaste werkwijze bij een offerte. Het offerteconcept uit de mail (OFF-10) krijgt
  ze mee in de opdracht aan het model.
- **Stand in v1:** aan (`sales.mjs:1180-1197`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven`, ook voor lezen (`sales.mjs:1181-1183`, `sales.mjs:1193`).
- **Schermen:** `lessenVenster` (`sales/schermen.js:356-367`), via de knop Lessen op de lijst (`sales/schermen.js:348`).
- **Routes, functie of taak:** `GET /api/offertelessen` (`sales.mjs:1181`), `POST /api/offertelessen` (`sales.mjs:1182`),
  `DELETE /api/offertelessen/:id` (`sales.mjs:1192`).
- **Regels:** een les is 5 tot 300 tekens (`sales.mjs:1185`, `migraties/1000-offerte-review.sql:9`); hooguit dertig lessen, met een slot op de
  tabel zodat twee gelijktijdige toevoegingen niet allebei de dertigste worden (`sales.mjs:1186-1187`). De ronde leest hooguit dertig lessen
  op volgorde van id (`offerte-uit-mail.mjs:110`). Audit `offerte.les` en `offerte.les_weg` (`sales.mjs:1189`, `sales.mjs:1195`).
- **Gegevens:** `offerte_les`.
- **Toets:** `toets-offerte-uit-mail.mjs:174-177`; de route staat ook in de rechtenlijsten van `orders/toets.mjs:327` en
  `portaal/toets.mjs:26`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/offertelessen'`, `'POST /api/offertelessen'`, `'DELETE /api/offertelessen/:id'` | `sales.mjs:1181`, `sales.mjs:1182`, `sales.mjs:1192` |
| `lessenVenster` | `sales/schermen.js:356` |
