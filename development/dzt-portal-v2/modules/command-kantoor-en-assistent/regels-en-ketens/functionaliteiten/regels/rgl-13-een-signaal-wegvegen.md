# RGL-13 Een signaal wegvegen

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar veegt een signaal weg van Open (Klaar). Het blijft weg zolang het geldt; komt het later opnieuw, dan opent de ronde het opnieuw.
- **Stand in v1:** aan; de route kijkt niet naar de flag. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar), nooit de agent; anders 404 `onbekend` (`regels/routes.mjs:101`, `regels/routes.mjs:117`).
- **Schermen:** Open, de veeg of knop Klaar op een signaal (`app.js:7811`), met de melding "signaal weg; het komt terug als het opnieuw gebeurt".
- **Routes, functie of taak:** `POST /api/regels` met `{ weg }` (`regels/routes.mjs:116-123`).
- **Regels:**
  - `weg` moet de vorm `regel:<16 hex>` hebben, anders 400 (`regels/routes.mjs:118`).
  - Alleen een treffer met stand `open` gaat op `weg`; anders 404 `onbekend of al weg` (`regels/routes.mjs:119-120`).
  - Audit `regel.weg` op `regel_treffer` met alleen het id van de regel (`regels/routes.mjs:121`).
  - Daarna houdt de ronde hem op `weg` zolang hij geldt (`regels/routes.mjs:81`); valt hij weg, dan `dicht`; een nieuwe treffer opent opnieuw (RGL-02).
- **Gegevens:** schrijft `regel_treffer`, `audit_event`.
- **Toets:** `regels/toets.mjs:202`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/regels'` | `regels/routes.mjs:116` |
| `poort` | `regels/routes.mjs:101` |
