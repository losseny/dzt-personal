# OFF-37 De Sales-schil op het portaal

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `/sales` op `portal.dztechnologies.dev` is een eigen schil om de schermen van Command heen, met de tabs Offertes, Orders, Licenties,
  Geld en Bedrijf en het menu van het portaal. Offertes is het startscherm. Een adres van een scherm dat hier niet bestaat gaat naar de
  klantkaart in Werk of naar Command.
- **Stand in v1:** aan, alleen voor de eigenaar: elke andere rol krijgt 404 op de pagina en op de routes (`sales/sales.html:6`,
  `sales/sales.js:1-2`, `server.mjs:280-309`, `server.mjs:1404`, `server.mjs:1550`). `[gecontroleerd]`.
- **Wie:** de eigenaar op het portaal (`portaalEigenaarMag`, `server.mjs:309`); met alleen `offerte.lezen` op het portaal niet de schil maar wel
  `GET /api/offertes` en de PDF zonder concepten (`server.mjs:310-315`, `server.mjs:1552`).
- **Schermen:** `sales/sales.html`, `sales/sales.js` (`SCHERMEN` op `sales/sales.js:148`, `TABS` op `sales/sales.js:155`); de schermen zelf uit
  `sales/schermen.js` en `orders/scherm.js` (`sales/sales.html:24-29`).
- **Routes, functie of taak:** statische bestanden `/sales`, `/sales.js`, `/sales.css`, `/sales-schermen.js` (`server.mjs:1241-1242`) en
  `/rekenaar.js`, `/offertestatus.js` (`server.mjs:1187`, `server.mjs:1192`); de API-routes van de offertes zoals in OFF-01 tot OFF-29.
- **Regels:** geen opslag op het toestel, geen servicewerker en geen beginscherm-app, zodat bedragen niet op het adres achterblijven
  (`sales/sales.html:6-8`, `sales/sales.js:6-7`). Geen conceptstapel, geen Verstuur, geen klantlezer en geen Gmail-koppeling starten: daarvoor
  linkt de schil naar Command (`sales/sales.js:6-7`, `sales/sales.js:82-83`). Bewust niet open op het portaal, ook niet voor de eigenaar:
  `POST /api/offertes`, `/api/deals`, `/api/v1/*`, `/api/klanten` en meer (`server.mjs:278-279`). De `api` uit `dzt-schil.js` geeft elke
  wijziging een Idempotency-Key (`sales/sales.js:12-13`). Een link naar `#klant/<id>` opent de klantkaart in Werk met een terugadres; een ander
  onbekend scherm opent in Command in een nieuw tabblad (`sales/sales.js:153`, `sales/sales.js:168-173`). `#vandaag` gaat naar
  `/salesapp#vandaag` (`sales/sales.js:150-153`, `sales/sales.js:181`). Lukt `/api/ik` niet met 403 of 404, dan "Sales is voor dit account
  niet beschikbaar" (`sales/sales.js:182-183`). Alle data gaat via `h()` als tekst, niet als opmaak (`sales/sales.js:5`).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `sales/toets.mjs` (blokken 1 tot 10), `portaal/toets.mjs:26`, `orders/toets.mjs:327`.
- **Zekerheid:** `[gecontroleerd]`. De tabs Orders, Licenties, Geld en Bedrijf horen bij andere modules (zie open-vragen, verkeerd ingedeeld).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SCHERMEN`, `TABS`, `toon`, `elders` | `sales/sales.js:148`, `sales/sales.js:155`, `sales/sales.js:157`, `sales/sales.js:153` |
| `PORTAAL_EIGENAAR_SCHIL`, `PORTAAL_EIGENAAR_ROUTES`, `PORTAAL_LEES_ROUTES` | `server.mjs:280`, `server.mjs:281`, `server.mjs:314` |
| `STATISCH` voor `/sales` | `server.mjs:1241` |
