# HOM-70 De eigen keuze van borden opslaan of intrekken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Per bord de knop Deze wil ik; een balk onderaan toont de keuze per rol, een veld voor een opmerking en de knop Opslaan. Een teamlid kiest per rol (IT of dev) meerdere borden uit vijftien, met een opmerking. Opnieuw kiezen past de keuze aan; een lege lijst trekt hem in. Bij het openen leest hij zijn eigen keuze terug.
- **Stand in v1:** zoals HOM-69; de routes zijn aan, zonder flag (`kantoor/dashboardkeuze.mjs:38-65`). `[gecontroleerd]`.
- **Wie:** Iedereen met een inlog behalve het agent-account en de rollen partner, marketing, klant en finance; die krijgen 404 (`GEEN`, `kantoor/dashboardkeuze.mjs:14`; `poort`, `kantoor/dashboardkeuze.mjs:35`). Op het portaaladres staat `dashboardkeuze` in `PORTAAL_PAD` (`server.mjs:267`). De rijbeveiliging laat alleen de eigen rijen schrijven, bijwerken en wissen (`migraties/1326-dashboardkeuze.sql:15-17`).
- **Schermen:** `/kies`.
- **Routes, functie of taak:** `POST /api/dashboardkeuze` met `{ rol, borden, opmerking }` (`kantoor/dashboardkeuze.mjs:51`; aangeroepen op `kies/scherm.js:122`); `GET /api/dashboardkeuze` geeft de eigen keuze als `mijn` (`kantoor/dashboardkeuze.mjs:38-44`; gelezen op `kies/scherm.js:136-138`). `maakDashboardKeuzeRoutes` wordt in `server.mjs` gemaakt en in de router gezet (`server.mjs:124`, `server.mjs:645`, `server.mjs:1022`).
- **Regels:**
  - Het scherm verstuurt alleen de rol van de open tab (`kies/scherm.js:122`). De knop is uit zolang het verzoek loopt (`kies/scherm.js:120`, `kies/scherm.js:125`). De eerder bewaarde keuze wordt bij het laden teruggezet (`kies/scherm.js:137-138`).
  - Alleen de velden `rol`, `borden` en `opmerking`; een ander veld geeft 400 (`kantoor/dashboardkeuze.mjs:53-54`).
  - `rol` is `it` of `dev` (`ROLLEN`, `kantoor/dashboardkeuze.mjs:12`, `kantoor/dashboardkeuze.mjs:55`).
  - `borden` is een lijst van hooguit 15 gehele getallen van 1 tot 15; dubbele vallen weg en de lijst wordt gesorteerd (`keurBorden`, `kantoor/dashboardkeuze.mjs:29-32`). De tabel eist ook 1 tot 15 borden van 1 tot 15 (`migraties/1326-dashboardkeuze.sql:8`).
  - `opmerking` is hooguit 500 tekens (`kantoor/dashboardkeuze.mjs:57`; ook `maxlength` in het veld, `kies/scherm.js:109`); de route haalt spaties aan begin en eind weg en maakt van een lege opmerking `null` (`kantoor/dashboardkeuze.mjs:58`).
  - Een lijst met borden wordt opgeslagen of bijgewerkt per persoon per rol, met de tijd in `op`; een lege lijst wist de rij voor die rol (`kantoor/dashboardkeuze.mjs:59-62`). Het scherm meldt dan dat de keuze is ingetrokken (`kies/scherm.js:123`).
  - Het antwoord is `{ rol, borden, opmerking }`; na intrekken is de opmerking `null` (`kantoor/dashboardkeuze.mjs:64`).
  - Lezen gebeurt in een transactie die alleen leest, met de context `learning.ik` en `learning.eigenaar` voor de rijbeveiliging (`kantoor/dashboardkeuze.mjs:41`, `learning/stof.mjs:334-340`).
  - Het log noemt alleen id, rol en het aantal borden; geen audit (`kantoor/dashboardkeuze.mjs:6`, `kantoor/dashboardkeuze.mjs:63`).
  - Een regel, geen model. Het CEO-bord staat hier niet (`kantoor/dashboardkeuze.mjs:3`, `kantoor/dashboardkeuze.mjs:6`).
- **Gegevens:** Leest en schrijft `dashboard_keuze` (`migraties/1326-dashboardkeuze.sql:5-12`).
- **Toets:** `kantoor/toets-dashboardkeuze.mjs:10-14` (`keurBorden`), `kantoor/toets-dashboardkeuze.mjs:34-48` (poort, velden, rol, kiezen, aanpassen, intrekken), `kantoor/toets-dashboardkeuze.mjs:57` (het log); in de keten via `package.json:18`. Geen toets gevonden voor `kies/`.
- **Zekerheid:** `[gecontroleerd]`; `kantoor/dashboardkeuze.mjs` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bewaar`, `balk`, `gekozen`, `opm` | `kies/scherm.js:119`, `kies/scherm.js:105`, `kies/scherm.js:44` |
| `maakDashboardKeuzeRoutes`, `poort`, `keurBorden` | `kantoor/dashboardkeuze.mjs:34`, `kantoor/dashboardkeuze.mjs:35`, `kantoor/dashboardkeuze.mjs:29` |
| `POST /api/dashboardkeuze` | `kantoor/dashboardkeuze.mjs:51` |
