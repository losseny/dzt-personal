# SVC-01 Toegang tot Service

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** of iemand Service ziet, wat hij ziet en of hij kan schrijven. Eén controle voor alle routes van Service en een tweede voor schrijven.
- **Stand in v1:** achter de flag `werk`, beginwaarde false (`migraties/1020-werk.sql:135`). Schrijven daarnaast achter `werk.schrijver`, beginwaarde false (`migraties/1091-werk-schrijver.sql:6`). De stand in productie is `[onbekend]`.
- **Wie:** `werk.gebruiken` (het team) ziet alles; `werk.eigen` (stagiair) alleen de items op zijn eigen naam.
- **Schermen:** de Werk-schil; zonder toegang toont het scherm "DZT … staat (nog) niet aan voor jouw account" (`werk/scherm.js:5023`). De knoppen Tickets, Dev, Wie doet wat en Projecten staan alleen bij `werk.gebruiken`, Beheer alleen bij `werk.beheren` (`werk/scherm.js:5031-5036`).
- **Routes, functie of taak:** `toegang` en `schrijven` in `maakWerkRoutes` (`werk/routes.mjs:116-125`); `vergrendel` en `item` (`werk/routes.mjs:127-146`); de host (`server.mjs:1337-1339`).
- **Regels:** zonder vlag `werk`, zonder een van de twee rechten of als agent: 404 `onbekend`, hetzelfde antwoord als een route die niet bestaat (`werk/routes.mjs:117`). Schrijven zonder `werk.schrijver`: 404 (`werk/routes.mjs:123`). Een item van een ander geeft een stagiair 404, alsof het niet bestaat (`werk/routes.mjs:130`, `werk/routes.mjs:144`). Een taak uit Linear (soort `taak`) is archief: schrijven geeft 409 (`werk/routes.mjs:132`). Een verouderde `row_version` geeft 409 (`werk/routes.mjs:133`). Op `service.` en `projecten.` bestaan alleen de paden in `WERK_PAD` en `WERK_SCHIL` (`server.mjs:250-251`, `server.mjs:1339`). Voor een stagiair op `app.` gelden de werk-routes in `STAGIAIR_ROUTES` (`server.mjs:331`). De module Werk per persoon uit haalt de rechten `werk.` weg (`hulp.mjs:55`).
- **Gegevens:** leest `feature_flag`, `werkitem`.
- **Toets:** `werk/toets.mjs` (kop: team ziet alles, stagiair alleen zijn eigen items, vlag uit = 404, de host).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toegang`, `schrijven`, `vergrendel`, `item` | `werk/routes.mjs:116`, `werk/routes.mjs:121`, `werk/routes.mjs:127`, `werk/routes.mjs:137` |
| `WERK_HOSTS`, `WERK_PAD`, `WERK_SCHIL` | `server.mjs:249-251` |
