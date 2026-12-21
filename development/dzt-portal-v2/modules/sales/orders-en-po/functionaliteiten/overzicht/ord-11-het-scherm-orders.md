# ORD-11 Het scherm Orders

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met tabs en één rustige tabel per tab; een rij per order met klant, offerte en project, de stap in de keten, het eerste signaal en het bedrag. Klikken opent de details.
- **Stand in v1:** aan op het portaal (`/sales#orders`). In Command bestaat `#orders` nog, maar Command stuurt de eigenaar van `app.dztechnologies.dev` en op het portaal door naar `/sales#orders` (`app.js:114-118`, `app.js:123-142`, `app.js:389-390`). `[gecontroleerd]`.
- **Wie:** de eigenaar. In het menu van Command alleen voor hem (`app.js:245`, `app.js:539`, `app.js:3124`, adres niet overgenomen); in het menu van het portaal met `command` uit `/api/ik` (`dzt-schil.js:673`). Op het portaal staan `/orders.js` en de routes alleen in de lijsten van de eigenaar (`server.mjs:280`, `server.mjs:291`).
- **Schermen:** `orders/scherm.js` zet `window.dztOrders`; geladen door Command (`app.js:2526-2528`, `app.js:368`) en door de pagina `/sales` (`sales/sales.js:86-87`, `sales/sales.js:148`, `sales/sales.js:155`). Geserveerd als `/orders.js` (`server.mjs:1238-1239`); in de cache van de servicewerker van Command (`sw.js:12`).
- **Routes, functie of taak:** leest `GET /api/orders?alles=1&offertes=1` (`orders/scherm.js:30`); de knoppen roepen ORD-09, ORD-10, ORD-12, ORD-16 en ORD-19 aan.
- **Regels:**
  - Tabs: Lopend, Inkoop stil, Te factureren, Offertes, Afgerond, elk met een teller; de tab staat in de hash (`#orders/stil` en zo verder) (`orders/scherm.js:17`, `orders/scherm.js:21-27`, `orders/scherm.js:31-32`, `orders/scherm.js:148`, `orders/scherm.js:153-154`).
  - Lopend: orders die niet gefactureerd of betaald zijn; Inkoop stil: orders in de gewone lijst met signaal `inkoop_stil`; Te factureren: niet rond en huidige stap Factureren of signaal `niet_gefactureerd`; Afgerond: gefactureerd of betaald (`orders/scherm.js:18-27`).
  - Boven de tabel het aantal en de som van de nettobedragen excl. btw (`orders/scherm.js:147`, `orders/scherm.js:155`).
  - De details: keten, Offerte (link `#offerte/<id>`, versie, status, wacht op akkoord), PO (link naar het gesprek, datum, automaat), Project (link `/werk#project/<id>` of Kies project), Inkooporders (link naar de PDF en naar `/inkooporder#project/<id>`), Inkoop (tellingen, de automatische wissel met Ongedaan, gedeeld met andere offertes), Volgende stap (taak, wie, deadline, + Taak), Factuur en Let op met eventueel Maak inkooptaken (`orders/scherm.js:104-129`).
  - De kleur van het signaal volgt `dztKleur('stil', …)` uit `dzt-schil.js` met de dagen sinds de laatste beweging, minstens 10 (`orders/scherm.js:134-135`).
  - Welke rijen open zijn, staat alleen in het geheugen van de pagina (`orders/scherm.js:28`).
  - De link naar een gesprek (`#gesprek/<id>`) bestaat alleen in Command; op het portaal opent `sales/sales.js` die daar (`orders/scherm.js:8-9`).
- **Gegevens:** geen eigen; via de routes.
- **Toets:** `orders/toets.mjs:298-412` (portaal, menu, één scherm), `sales/toets.mjs:27-39`.
- **Zekerheid:** `[gecontroleerd]`; de weergave in een browser is niet getoetst.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztOrders`, `TABS`, `IN_TAB`, `details`, `rij`, `teken` | `orders/scherm.js:10`, `orders/scherm.js:17`, `orders/scherm.js:21`, `orders/scherm.js:104`, `orders/scherm.js:136`, `orders/scherm.js:149` |
| `toonOrders` in Command en op het portaal | `app.js:2528`, `sales/sales.js:87` |
