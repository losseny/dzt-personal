# GEH-08 De keuzelijst van kansen voor een offerte

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie offertes mag lezen krijgt de lijst van kansen om een offerte aan te hangen. De route heet nog naar Notion; de lijst komt uit de eigen tabel `deal`.
- **Stand in v1:** aan.
- **Wie:** `offerte.lezen` (`koppeling.mjs:161`). Op het portaal staat de route in de lijst voor de eigenaar (`server.mjs:296`, `server.mjs:309`).
- **Schermen:** geen scherm in deze module; `sales/schermen.js:296`, `sales/schermen.js:378` en `sales/schermen.js:643` vragen de lijst op (module offertes).
- **Routes, functie of taak:** `GET /api/notiondeals` (`koppeling.mjs:160-164`).
- **Regels:** Zonder het recht: 403 (`koppeling.mjs:161`). Elke rij heeft `extern_id` in de vorm `kans-<id>` en een titel van de naam van de kans met de klantnaam erachter als die er is (`koppeling.mjs:162`). Kansen in de fase `Closed` of `Lost` staan achteraan; daarbinnen op naam (`koppeling.mjs:163`). Het commentaar noemt 15 november 2026 als dag waarop de lijst uit DZT kwam in plaats van uit Notion (`koppeling.mjs:159`).
- **Gegevens:** leest `deal`, `klant`.
- **Toets:** `toets.mjs:359` (rechten), `toets.mjs:1505-1507`; de route staat ook in de lijsten van `portaal/toets.mjs:26` en `orders/toets.mjs:327` (niet gelezen wat die beweren).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/notiondeals'` | `koppeling.mjs:160` |
| de lijst voor de eigenaar op het portaal | `server.mjs:281`, `server.mjs:296` |
