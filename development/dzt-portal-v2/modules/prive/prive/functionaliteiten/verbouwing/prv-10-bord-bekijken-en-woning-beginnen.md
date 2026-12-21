# PRV-10 Verbouwing: het bord bekijken en de woning beginnen

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één kanbanbord voor één woning: kolommen zijn stappen, kaarten zijn wat er in die stap moet gebeuren. De eerste keer geeft
  de eigenaar de woning een naam; het bord krijgt dan vaste beginstappen. De naam van de woning is later te wijzigen.
- **Stand in v1:** achter de flag `cc.verbouwing` (false, `migraties/602-verbouwing.sql:61`); uit = 404 (`verbouwing/routes.mjs:40`).
  Het menu-item staat er altijd (`app.js:567`, zie PRV-01).
- **Wie:** de eigenaar.
- **Schermen:** Command `#verbouwing`, `toonVerbouwing` (`app.js:9309-9353`): het beginformulier (`app.js:9315-9320`), de kop met het
  aantal klare kaarten, de som van de kosten op de kaarten en de knop om de woning te hernoemen (`app.js:9322-9323`, `app.js:9346-9349`).
- **Routes, functie of taak:** `GET /api/verbouwing` (`verbouwing/routes.mjs:64-77`); `POST /api/verbouwing` met `{ woning }`
  (`verbouwing/routes.mjs:91-105`). Het antwoord van elke POST is het hele bord (`verbouwing/routes.mjs:79`, `verbouwing/routes.mjs:175`).
- **Regels:**
  - Precies één handeling per POST (`verbouwing/routes.mjs:82-83`); zonder woning is alleen `woning` toegestaan, anders 409
    "begin met de woning" (`verbouwing/routes.mjs:87-88`).
  - Naam van de woning 1 tot 120 tekens (`verbouwing/routes.mjs:92`).
  - Een nieuwe woning krijgt de stappen uit `BEGINSTAPPEN` met volgorde in stappen van tien (`verbouwing/routes.mjs:18-19`,
    `verbouwing/routes.mjs:95-97`).
  - Hernoemen vraagt de `row_version`; is die veranderd, dan 409 (`verbouwing/routes.mjs:99-102`).
  - Lezen in een alleen-lezen-transactie met de context `verbouwing.owner_id` (`verbouwing/routes.mjs:66-69`, `verbouwing/routes.mjs:41`).
- **Gegevens:** leest en schrijft `personal_verbouwing.woning`, `stap`, `taak`.
- **Toets:** `verbouwing/toets.mjs:49`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/verbouwing'`, `bord` | `verbouwing/routes.mjs:64`, `verbouwing/routes.mjs:43` |
| `case 'woning'` | `verbouwing/routes.mjs:91` |
| `toonVerbouwing` | `app.js:9309` |
