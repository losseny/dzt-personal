# SRV-30 De urenroutes die in server.mjs staan

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** vijf routes van de module Uren staan in `server.mjs` zelf: uren van een periode lezen, een uur schrijven, wijzigen en wissen en het overzicht met CSV. Ze zijn beschreven bij de module Uren; hier alleen waar ze staan.
- **Stand in v1:** aan.
- **Wie:** zie de module Uren (`uur.eigen`, `uur.alle.lezen`, `uur.alle.schrijven`, `rapport.alle`, `tarief.lezen`).
- **Schermen:** zie de module Uren.
- **Routes, functie of taak:**

| Route | Vindplaats | Functionaliteit bij Uren |
|---|---|---|
| `GET /api/uren` | `server.mjs:698`, functie `uren` `server.mjs:564-583` | URN-01 |
| `POST /api/uren` | `server.mjs:699-707` | URN-02 |
| `PUT /api/uren/:id` | `server.mjs:708-720` | URN-03 |
| `DELETE /api/uren/:id` | `server.mjs:721-731` | URN-04 |
| `GET /api/rapport` en `GET /api/rapport?csv` | `server.mjs:732-743`, `server.mjs:1624-1633` | URN-14 |

- **Regels:**
  - `periode` keurt `van` en `tot`: geldige datums, `van` niet na `tot` en hooguit 400 dagen (`server.mjs:557-562`). In `server.mjs` gebruiken alleen `uren` en `GET /api/rapport` deze keuring (`server.mjs:565`, `server.mjs:733`).
  - De CSV wordt in de router gemaakt, voor de routetabel wordt aangeroepen, met `csv(...)` (SRV-35) en de bestandsnaam `uren-<van>-<tot>.csv` (`server.mjs:1624-1632`).
- **Gegevens:** `uur`, `uur_week`, `rit`, `projectstap_uur`, `gebruiker`, `project`, `klant`, `taak` (zie de module Uren).
- **Toets:** `toets.mjs:263-306`, `toets.mjs:445`.
- **Zekerheid:** `[gecontroleerd]` dat de routes hier staan; het gedrag is beschreven en gecontroleerd in de module Uren.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uren`, `periode` | `server.mjs:564`, `server.mjs:557` |
| CSV van het overzicht | `server.mjs:1624` |
| Module Uren | `../../../../uren-en-reizen/uren/uren.md` |
