# KTH-35 Een dashboard kiezen (Kies je dashboard)

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een teamlid kiest per rol (IT of dev) welke van de vijftien dashboardvormen hij mooi vindt, meerdere tegelijk, met een opmerking. Opnieuw kiezen past de keuze aan; een lege lijst trekt hem in. Hij leest zijn eigen keuze terug.
- **Stand in v1:** aan; geen flag (`kantoor/dashboardkeuze.mjs:38-65`). `[gecontroleerd]`.
- **Wie:** iedereen behalve de agent en de rollen partner, marketing, klant en finance; die krijgen 404 (`GEEN`, `kantoor/dashboardkeuze.mjs:14`, `kantoor/dashboardkeuze.mjs:35`). Op het portaal via `PORTAAL_PAD` (`server.mjs:267`). De rijbeveiliging: alleen de eigen rijen schrijven en wissen (`migraties/1326-dashboardkeuze.sql:13-17`).
- **Schermen:** de pagina `/kies` (`kies/kies.html`, `kies/scherm.js`, geserveerd op `server.mjs:1224`, toegestaan op het portaal via `PORTAAL_SCHIL`, `server.mjs:268`); opslaan op `kies/scherm.js:122`, lezen op `kies/scherm.js:136`. Het scherm hoort bij de module home. Het scherm bevat voorbeeldgegevens met namen (`kies/scherm.js:9` en verder, namen niet overgenomen).
- **Routes, functie of taak:** `GET /api/dashboardkeuze` (`kantoor/dashboardkeuze.mjs:38`), `POST /api/dashboardkeuze` (`kantoor/dashboardkeuze.mjs:51`).
- **Regels:**
  - Alleen de velden `rol`, `borden` en `opmerking`; onbekende velden 400 (`kantoor/dashboardkeuze.mjs:53-54`).
  - `rol` is `it` of `dev` (`ROLLEN`, `kantoor/dashboardkeuze.mjs:12`, `kantoor/dashboardkeuze.mjs:55`).
  - `borden` een lijst van hooguit 15 gehele getallen van 1 tot 15; dubbele vallen weg en de lijst wordt gesorteerd (`keurBorden`, `kantoor/dashboardkeuze.mjs:29-32`).
  - `opmerking` hooguit 500 tekens (`kantoor/dashboardkeuze.mjs:57`).
  - Een lijst met borden wordt opgeslagen of bijgewerkt per persoon per rol; een lege lijst wist de keuze voor die rol (`kantoor/dashboardkeuze.mjs:59-62`).
  - Het log noemt alleen id, rol en het aantal borden (`kantoor/dashboardkeuze.mjs:63`).
  - Een regel, geen model (`kantoor/dashboardkeuze.mjs:6`). Het CEO-bord staat hier niet (`kantoor/dashboardkeuze.mjs:3`).
- **Gegevens:** leest en schrijft `dashboard_keuze`.
- **Toets:** `kantoor/toets-dashboardkeuze.mjs:34-48`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakDashboardKeuzeRoutes`, `keurBorden` | `kantoor/dashboardkeuze.mjs:34`, `kantoor/dashboardkeuze.mjs:29` |
| De pagina `/kies` | `kies/scherm.js:1`, `server.mjs:1224` |
