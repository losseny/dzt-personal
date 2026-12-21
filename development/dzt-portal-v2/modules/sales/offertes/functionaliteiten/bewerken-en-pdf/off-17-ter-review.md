# OFF-17 Ter review

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een concept ter review zetten: de server maakt een rapport van vaste controles met per punt rood of let op. Het is advies;
  versturen blijft een eigen knop. Review klaar haalt het rapport weg.
- **Stand in v1:** aan (`sales.mjs:1199-1207`, `offerte-regels.mjs:54-80`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` en `tarief.lezen`, omdat het rapport marges noemt (`sales.mjs:1200`).
- **Schermen:** knop Ter review of Opnieuw controleren (`sales/schermen.js:902-903`) en blok Ter review met Review klaar
  (`sales/schermen.js:967-969`).
- **Routes, functie of taak:** `POST /api/offertes/:id/review` met `{ aan: true }` of `{ aan: false }` (`sales.mjs:1199`); `reviewOfferte`
  (`offerte-regels.mjs:54`).
- **Regels:** alleen bij een concept dat geen import is (`sales.mjs:1202`). De controles: de PDF hoort niet bij de inhoud of de kitcontrole is
  rood (rood); de regels wijken af van de calculatie (let op); een marge onder twintig procent per onderdeel (let op); minder cameralicenties
  dan camera's (rood); geen werkregel (let op); er staan open punten (let op); een reactietijd in klokuren naast supporttijden (rood als
  `08:00` in de teksten staat, anders let op); "dezelfde dag" naast "werkuren" (let op) (`offerte-regels.mjs:56-79`). Audit
  `offerte.ter_review` met het aantal rode punten, of `offerte.review_af` (`sales.mjs:1205`).
- **Gegevens:** schrijft `offerte.review_op` en `offerte.review` (`migraties/1000-offerte-review.sql:3`).
- **Toets:** `toets-offerte-uit-mail.mjs:180-188`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/review'` | `sales.mjs:1199` |
| `reviewOfferte` | `offerte-regels.mjs:54` |
