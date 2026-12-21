# SRV-21 CSRF-controle

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een wijzigend verzoek wordt alleen aangenomen als JSON en zonder vreemde herkomst.
- **Stand in v1:** aan.
- **Wie:** elk wijzigend verzoek via de router, DZT Mail en de ingangen die `csrf(req)` aanroepen.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `csrf(req)` (`server.mjs:1172-1177`).
- **Regels:**
  - Behalve bij DELETE moet `content-type` beginnen met `application/json`, anders 415 (`server.mjs:1174`).
  - Is er een kop `origin`, dan moet de host daarvan gelijk zijn aan de kop `host`, anders 403 (`server.mjs:1175-1176`).
  - Aangeroepen in de router (`server.mjs:1620`), bij DZT Mail voor alles behalve GET (`server.mjs:1609`), bij `/auth/uit` (`server.mjs:1409`), de klantlogin (`server.mjs:1365`), de offertelink (`server.mjs:1384`), het opleverakkoord (`server.mjs:1393`), het slot van de eigenaar (`server.mjs:1522`) en bij het seintje, de seinen, stemnotities en Neryx (`server.mjs:1428-1480`).
  - Niet aangeroepen in `server.mjs` bij Rinkel, idee, deel, de upload van de webofferte en de MCP-host (`server.mjs:1294-1314`, `server.mjs:1447-1463`).
- **Gegevens:** geen.
- **Toets:** geen blok met deze naam in de kopregels van `toets.mjs`; `toets.mjs:210-212` stuurt bij elke aanroep JSON mee.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `csrf` | `server.mjs:1173` |
