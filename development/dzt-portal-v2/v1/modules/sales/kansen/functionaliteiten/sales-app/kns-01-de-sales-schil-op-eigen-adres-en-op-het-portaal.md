# KNS-01 De Sales-schil op een eigen adres en op het portaal

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** DZT Sales is een losse schil (`/salesapp`) met een tabbalk (Pijplijn, Klanten, Vandaag, Klaar, Menu), een lade en zijbalk met alle weergaven, een kaart Hulp en een link terug naar Command. De schil draait op `sales.dztechnologies.dev` en op het portaal.
- **Stand in v1:** achter de flag `salesapp` (beginwaarde false, `migraties/1030-salesapp.sql:6-8`). Op het Sales-adres komt alleen binnen wie een JWT van de eigen Access-app heeft; zonder `sales_aud` is het adres onbereikbaar (`server.mjs:431`). `[gecontroleerd]`.
- **Wie:** de eigenaar (`cc.eigenaar` en het adres van de eigenaar, `fit/routes.mjs:17`) of het recht `sales.gebruiken`; nooit het agent-account (`salesapp/routes.mjs:39`). Geen rol heeft `sales.gebruiken` in de migraties (`migraties/1030-salesapp.sql:9-10`). Op het portaal alleen de eigenaar (`server.mjs:280`, `server.mjs:289-290`, `server.mjs:1550`).
- **Schermen:** `/salesapp` (`server.mjs:1244-1245`); op `sales.dztechnologies.dev` opent `/` de schil (`server.mjs:1585`); in het portaalmenu Vandaag (`/salesapp#vandaag`) en Deals (`/salesapp`) onder Sales (`dzt-schil.js:672`); in Command het menu-item Sales-dashboard (`app.js:541`).
- **Routes, functie of taak:** de schil zelf (`salesapp/salesapp.html`, `salesapp/salesapp.js`, `salesapp/salesapp.webmanifest`); de lijst van paden op het Sales-adres `SALES_PAD` en `SALES_SCHIL` (`server.mjs:255-258`); de poort `salesMag` (`server.mjs:1340-1342`).
- **Regels:** op het Sales-adres bestaat alleen wat in `SALES_PAD` of `SALES_SCHIL` staat; al het andere geeft 404 (`server.mjs:256-258`, `server.mjs:1342`). De tabbalk toont de eerste vier weergaven uit `BLOKKEN` plus Menu (`salesapp/salesapp.js:725`, `salesapp/salesapp.js:735`). Het adres `#vandaag` of `#klanten` kiest de weergave (`salesapp/salesapp.js:786`, `salesapp/salesapp.js:792`). De link Naar Command verschijnt op een eigen adres alleen als `/api/ik` `command` geeft (`salesapp/salesapp.js:39-43`, `salesapp/salesapp.js:793`). Op het portaal openen links naar offertes, orders, facturen, inkoop en geld in `/sales`; de rest in Command (`salesapp/salesapp.js:48-50`). Terug op de tab ververst de schil hooguit eens per minuut (`salesapp/salesapp.js:795`). Uit (404) toont "DZT Sales staat uit of is niet voor dit account." (`salesapp/salesapp.js:771`). De schil schrijft niets in `localStorage`, `sessionStorage` of IndexedDB (gezocht in `salesapp/salesapp.js` en `salesapp/salesapp.html`, niets gevonden).
- **Gegevens:** geen eigen tabel.
- **Toets:** `salesapp/toets.mjs:131`, `salesapp/toets.mjs:158`, `salesapp/toets.mjs:166`, `salesapp/toets.mjs:188`, `salesapp/toets.mjs:214`, `salesapp/toets.mjs:266`.
- **Zekerheid:** `[gecontroleerd]`. Of de schakelaar en `sales_aud` in productie aan staan is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SALES`, `SALES_PAD`, `SALES_SCHIL`, `salesMag` | `server.mjs:255-258` |
| `BLOKKEN`, `kies`, `teken`, `route`, `start` | `salesapp/salesapp.js:725`, `salesapp/salesapp.js:729`, `salesapp/salesapp.js:750`, `salesapp/salesapp.js:775`, `salesapp/salesapp.js:768` |
| `naarCommand`, `hulpKaart` | `salesapp/salesapp.js:39`, `salesapp/salesapp.js:706` |
