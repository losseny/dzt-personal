# OFF-38 Offertes in Command

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Command staan de schermen Offertes, Offerte en Calculatie onder het menu Klanten en sales, met dezelfde code als op het portaal.
  Op het portaal stuurt Command die schermen door naar `/sales`.
- **Stand in v1:** aan op `app.dztechnologies.dev`; doorgestuurd op het portaal (`app.js:112-117`). Volgens het commentaar stuurt
  `app.dztechnologies.dev` sinds 19 december 2026 zelf door naar het portaal (`app.js:123-127`); wie offertes alleen leest blijft daarvoor op
  `app.` (`app.js:125-126`, `app.js:128-134`). `[gecontroleerd]`.
- **Wie:** de routes vragen `offerte.lezen` (`sales.mjs:668`); het menu-item heeft geen voorwaarde in zijn rij (`app.js:538`), of het menu per recht filtert is niet nagegaan `[onbekend]`.
- **Schermen:** `SCHERMEN` met `offertes`, `offerte`, `calculatie` (`app.js:368`); menu `#offertes` (`app.js:538`); `index.html` laadt
  `rekenaar.js`, `offertestatus.js` en `sales-schermen.js` vóór `app.js` (`index.html:1875-1880`, `sales/schermen.js:2`).
- **Routes, functie of taak:** geen eigen routes; `portaalPlek` en `SALES_HASH` (`app.js:114-117`).
- **Regels:** `sales/schermen.js` is een klassiek script; alles is globaal en een dubbele naam met de schil of `app.js` laat niets laden
  (`sales/schermen.js:1-5`, `sales/sales.js:4-5`; bewaakt door `sales/toets.mjs:26`). Op het portaal gaan `offertes`, `offerte`, `calculatie`,
  `orders`, `facturen`, `factuur`, `inkoop` en `geld` naar `/sales` (`app.js:114`, `app.js:118`). De Gmail-koppeling starten kan in Command
  (`app.js:2845-2848`).
- **Gegevens:** geen.
- **Toets:** `sales/toets.mjs` (blok 1 en 2: namen en dubbele namen).
- **Zekerheid:** `[gecontroleerd]`; de wachtrij van Command voor offerteroutes is niet onderzocht `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SALES_HASH`, `portaalPlek`, `doelOpPortaal` | `app.js:114`, `app.js:117`, `app.js:129` |
| `SCHERMEN`, menu | `app.js:368`, `app.js:538` |
