# ZOE-31 De eigen todo's lezen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker ziet zijn privélijst: de open todo's en wat hij vandaag afvinkte, zodat een misklik terug kan.
- **Stand in v1:** aan (`server.mjs:1027`).
- **Wie:** de eigen kring: elk account behalve de agent en de rollen `finance`, `partner`, `marketing`, `klant` en `kantoorscherm` (`eigentodo/routes.mjs:22`, `hulp.mjs:13-14`). Elke query leest alleen todo's van `ik.id`; ook de eigenaar ziet die van een ander niet (`eigentodo/routes.mjs:3`, `eigentodo/routes.mjs:28`).
- **Schermen:** het paneel Mijn todo's op Home ([ZOE-36](zoe-36-het-paneel-mijn-todos-op-home.md)).
- **Routes, functie of taak:** `GET /api/eigentodo` (`eigentodo/routes.mjs:26`), aangemaakt door `maakEigenTodoRoutes` (`eigentodo/routes.mjs:21`).
- **Regels:**
  - Buiten de kring: 404 (`eigentodo/routes.mjs:22`).
  - Getoond worden todo's zonder `af_op` en todo's die vandaag zijn afgevinkt, gerekend vanaf middernacht in de tijdzone Europe/Amsterdam (`eigentodo/routes.mjs:28`).
  - Volgorde: open eerst, dan op deadline (zonder deadline achteraan), dan op id (`eigentodo/routes.mjs:29`).
  - Per todo: `id`, `tekst`, `deadline` als JJJJ-MM-DD en `af_op` (`eigentodo/routes.mjs:10`).
  - Het antwoord zegt met `project` of de knop Project mag: het recht `werk.gebruiken` en de flag `werk` aan (`eigentodo/routes.mjs:30`).
  - Slot van de server: `eigentodo` staat in de lijst van het portaal (`server.mjs:267`).
- **Gegevens:** leest `eigen_todo` en `feature_flag`.
- **Toets:** `eigentodo/toets.mjs` (regels 23-34, 44, 58-60).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakEigenTodoRoutes` | `eigentodo/routes.mjs:21` |
| `poort` | `eigentodo/routes.mjs:22` |
| `GET /api/eigentodo` | `eigentodo/routes.mjs:26` |
| `VELDEN` | `eigentodo/routes.mjs:10` |
| `inKring`, `BUITEN_KRING` | `hulp.mjs:13-14` |
