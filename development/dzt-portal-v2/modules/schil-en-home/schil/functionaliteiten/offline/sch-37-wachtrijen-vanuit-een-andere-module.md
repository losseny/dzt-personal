# SCH-37 De wachtrijen van Uren en Service versturen vanuit een andere module

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wat in de wachtrij van Uren of Service op het toestel staat, wordt ook verstuurd als de gebruiker op een andere pagina van hetzelfde adres zit.
- **Stand in v1:** achter de flag `portaal.offline` (beginwaarde `false`, `migraties/1194-portaal-offline.sql:6`). `/api/ik` geeft `portaal_offline: true` als die vlag aan staat en de gebruiker de eigenaar is, of `portaal.offline.team` aan staat, of `portaal.offline.account:<id>` aan staat (`server.mjs:664`). `[gecontroleerd]`.
- **Wie:** wie `portaal_offline` heeft. Service: met het recht `werk.gebruiken` of `werk.eigen`. Uren: met het recht `uur.eigen` (`dzt-schil.js:414-415`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen eigen route. `dztOffline.wachtrijen(ik, vanNetwerk)` (`dzt-schil.js:410-420`); laadt `/werk-offline.js` en `/uren-offline.js` (modules service en uren).
- **Regels:** zonder `portaal_offline` gebeurt er niets (`dzt-schil.js:411`). Een script wordt alleen geladen als de pagina de rij nog niet heeft (`window.OFFLINE`, `window.UrenOffline`) (`dzt-schil.js:414-415`). Voor Uren ook alleen als `UrenOffline.aan()` waar is; dan wordt de rij meteen verstuurd, bij het event `online` en elke 30000 ms zolang er iets wacht (`dzt-schil.js:415-418`). Laadt het script niet, dan gebeurt er niets (`dzt-schil.js:413`).
- **Gegevens:** geen eigen gegevens; de wachtrijen staan bij de modules uren en service.
- **Toets:** `portaal/toets.mjs` (blok offline vanaf regel 125; de regels over `wachtrijen` zijn niet afzonderlijk nagelezen).
- **Zekerheid:** `[gecontroleerd]` voor deze functie; wie hem aanroept is niet gelezen (het commentaar noemt Home, Learning, Service en Uren, `CLAUDE.md:2369`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `wachtrijen` | `dzt-schil.js:410` |
