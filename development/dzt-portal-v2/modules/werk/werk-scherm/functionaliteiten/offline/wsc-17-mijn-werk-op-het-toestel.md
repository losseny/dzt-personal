# WSC-17 Mijn werk op het toestel

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met de schakelaar van het portaal offline aan bewaart de schil Mijn werk vanzelf bij elke GET, zonder knop, zodat Service ook zonder verbinding opent met de eigen tickets, taken en updatevragen.
- **Stand in v1:** achter de flag `portaal.offline`, beginwaarde false (`migraties/1194-portaal-offline.sql:6`); voor anderen dan de eigenaar ook `portaal.offline.team` (false, `migraties/1194-portaal-offline.sql:7`) of `portaal.offline.account:<id>` (`server.mjs:663-664`). De stand in productie is `[onbekend]`.
- **Wie:** de eigenaar met `portaal.offline` aan; anderen met daarnaast `portaal.offline.team` of hun eigen `portaal.offline.account:<id>` (`server.mjs:664`).
- **Schermen:** Mijn werk (module Service), ook zonder verbinding.
- **Routes, functie of taak:** `GET /api/ik` zegt `portaal_offline: true` (`server.mjs:664`); `OFFLINE.zetAltijd` (`werk/offline.js:434-443`, `werk/scherm.js:5040`). Bewaard worden `/api/mijnwerk`, `/api/werk?filter=mijn` en `/api/werkupdates` (`ALTIJD`, `werk/offline.js:40`). De schakelaars zet `npm run uren -- portaal ...` (`scripts/uren.mjs:13`, `scripts/uren.mjs:54-71`).
- **Regels:**
  - Met de schakelaar aan gaat `/api/ik` ook op het toestel, anders start Service zonder verbinding niet (`werk/offline.js:437-438`).
  - Zegt de server uit, dan gaan de kopieën van Mijn werk weg; `/api/ik` ook als er geen project op het toestel staat (`werk/offline.js:439-442`). Dit gebeurt alleen bij een start met verbinding (`werk/offline.js:436`).
  - De lijst van collega's (`team`) gaat er bij Mijn werk uit (`werk/offline.js:45-46`).
  - Met de schakelaar aan gaat de wachtrij van Werk ook weg vanuit een andere module op hetzelfde adres, voor wie `werk.gebruiken` of `werk.eigen` heeft (`dzt-schil.js:410-414`).
- **Gegevens:** `feature_flag` (`portaal.offline`, `portaal.offline.team`, `portaal.offline.account:<id>`); IndexedDB `kopie`.
- **Toets:** `werk/toets-offline.mjs:25-40`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ALTIJD`, `zetAltijd` | `werk/offline.js:40`, `werk/offline.js:434` |
| `portaal_offline` in `/api/ik` | `server.mjs:664` |
| `dztOffline.wachtrijen` | `dzt-schil.js:410` |
