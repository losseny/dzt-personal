# SVC-53 Dev-velden en naar Dev en terug

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een dev-item het product, de repo en een link naar GitHub (branch of PR); een ticket naar het Dev-bord zetten en terug, met behoud van sleutel, berichten en geschiedenis. Het portaal schrijft nooit naar GitHub.
- **Stand in v1:** achter `werk` en `werk.schrijver`. `[gecontroleerd]`.
- **Wie:** de velden: `werk.gebruiken`; de soort wisselen: `werk.beheren`, anders 403 (`werk/routes.mjs:216`).
- **Schermen:** de velden in het blad Aanpassen bij een dev-item (`werk/scherm.js:1549-1554`, `werk/scherm.js:1573`); Naar Dev of Naar tickets in het detail na een bevestiging (`werk/scherm.js:1512-1521`); Product, repo en GitHub in het detail (`werk/scherm.js:1036-1037`).
- **Routes, functie of taak:** `PUT /api/werk/:id` met `soort`, `product`, `repo`, `link` (`werk/routes.mjs:213-224`).
- **Regels:** soort alleen ticket of dev; een taak uit Linear kan niet (`werk/routes.mjs:213-218`, `werk/routes.mjs:132`). Product, repo en link alleen op een dev-item (`werk/routes.mjs:221`). Product en repo uit vaste lijsten (`werk/routes.mjs:222-223`, `werk/kern.mjs:63-64`). De link: https, host precies github.com, geen spaties, geen gebruiker, wachtwoord of poort, hooguit 500 tekens (`werk/kern.mjs:69-72`); ook als CHECK in de database (`migraties/1370-dev-bord.sql:5-8`). De wissel staat in het werklog en de audit (`werk/routes.mjs:238`). Migratie 1370 vulde het product van bestaande dev-items met een regel op sleutel en titel (`migraties/1370-dev-bord.sql:12-18`).
- **Gegevens:** schrijft `werkitem` (`soort`, `product`, `repo`, `link`), `werkbericht`.
- **Toets:** `werk/toets-dev.mjs` (product, repo en link alleen op een dev-item, de link alleen naar github.com).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `soort`, `product`, `repo`, `link` in `wijzig` | `werk/routes.mjs:215-224` |
| `isGithubLink` | `werk/kern.mjs:69` |
| `soortKnop` | `werk/scherm.js:1512` |
