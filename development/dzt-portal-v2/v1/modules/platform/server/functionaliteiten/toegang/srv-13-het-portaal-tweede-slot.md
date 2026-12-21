# SRV-13 Het portaal: wat alleen de eigenaar ziet en wat een rol mag lezen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het portaal bestaat de lijst voor iedereen (`portaalMag`). Al het andere dat het eerste slot doorliet (Sales, Command) bestaat daar alleen voor de eigenaar zelf. Twee leesroutes van Sales zijn open voor wie het recht heeft.
- **Stand in v1:** aan.
- **Wie:** de eigenaar (niet de koppeling); voor lezen ook wie `offerte.lezen` of `deal.lezen` heeft.
- **Schermen:** `/portaal` (module home), `/command` (geeft `index.html`, module command), `/sales` (module offertes).
- **Routes, functie of taak:** `PORTAAL_EIGENAAR_SCHIL`, `PORTAAL_EIGENAAR_ROUTES`, `portaalEigenaarMag` (`server.mjs:280-309`); `PORTAAL_LEES_ROUTES`, `portaalLeesMag` (`server.mjs:314-315`); `commandOpPortaal` (`server.mjs:1258`); het slot na de identiteit (`server.mjs:1548-1552`).
- **Regels:**
  - Op het portaal, een pad buiten `portaalMag`, niet de eigenaar en niet `portaalLeesMag`: 404 (`server.mjs:1550`).
  - `portaalLeesMag`: nooit de koppeling; met `offerte.lezen` `GET /api/offertes` en de PDF van een offerte; met `deal.lezen` `GET /api/kansen` en één kans (`server.mjs:314-315`).
  - Wie zo leest krijgt `ik.zonderConcept = true` mee (`server.mjs:1552`).
  - `commandOpPortaal`: `/command`, elk pad dat met `/api/` begint en elke GET op een pad uit `STATISCH` komen door het eerste slot (`server.mjs:1258`).
  - De eigenaar wordt herkend met `isFitEigenaar(ik, EIGENAAR)` uit `fit/routes.mjs` (`server.mjs:71`, `server.mjs:1550`): de permissie `cc.eigenaar` en het e-mailadres gelijk aan `EIGENAAR` (`fit/routes.mjs:17`).
- **Gegevens:** geen tabellen.
- **Toets:** `portaal/toets.mjs:3-50` (in de keten, `package.json:18`).
- **Zekerheid:** `[gecontroleerd]` voor de werking; de lijst `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:281-308`) is gelezen maar niet vergeleken met de routes van Sales en Geld.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `portaalEigenaarMag` | `server.mjs:309` |
| `portaalLeesMag` | `server.mjs:315` |
| `commandOpPortaal` | `server.mjs:1258` |
| Tweede slot op het portaal | `server.mjs:1550-1552` |
