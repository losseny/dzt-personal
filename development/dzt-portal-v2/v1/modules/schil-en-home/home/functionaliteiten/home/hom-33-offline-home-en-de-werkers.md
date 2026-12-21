# HOM-33 Offline: Home op het toestel en de werkers klaarzetten

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Met de schakelaar aan mag Home een vaste lijst van eigen gegevens zonder verbinding tonen. Home registreert dan ook de servicewerkers van de modules, vraagt vaste opslag en laat de wachtrijen van Uren en Service versturen. Staat de schakelaar uit, dan ruimt Home de caches en de werker van Home op.
- **Stand in v1:** achter de flag `portaal.offline`, beginwaarde false, met `portaal.offline.team`, beginwaarde false; per persoon `portaal.offline.account:<id>` (`migraties/1194-portaal-offline.sql:5-7`, `server.mjs:662-664`). `[gecontroleerd]`; de stand in productie is `[onbekend]`.
- **Wie:** Met `portaal.offline` aan: de eigenaar; het team pas met `portaal.offline.team` of de sleutel per account (`server.mjs:664`).
- **Schermen:** Geen eigen scherm; werkt op Home op het pad `/` (`portaal/portaal.js:18`).
- **Routes, functie of taak:** Geen eigen route; het veld `portaal_offline` in `GET /api/ik` (`server.mjs:664`). Functies: `dztOffline.pagina` met de lijst van paden en `offlineKlaar` (`portaal/portaal.js:12-13`, `portaal/portaal.js:16-46`, `portaal/portaal.js:2768-2769`).
- **Regels:** De lijst noemt `/api/ik`, `mijnwerk`, `learning`, `seizoen`, `jedag`, `inbox`, `profiel`, `eigentodo`, `feedback`, de week en de uren van de eigen gebruiker en de agenda met werktijd (`portaal/portaal.js:12-13`). Zonder echt antwoord op `/api/ik` gebeurt er niets (`portaal/portaal.js:17`). Staat de schakelaar uit, dan gaan de caches `dzt-portaal-aan`, `dzt-portaal-1` en `dzt-learning-1` weg en worden de werkers van Home en Learning uitgeschreven, maar alleen als er geen pushabonnement op zit (`portaal/portaal.js:19-31`). Met de schakelaar aan: `navigator.storage.persist()`, de bewaarde kennisartikelen verversen voor wie in Learning kan, de werkers van Home en Learning registreren en het bericht `dzt-vooraf` sturen, de werker van Service bij `werk.gebruiken` of `werk.eigen` en die van Uren bij `uur.eigen` (`portaal/portaal.js:33-45`). De werkers alleen op het pad `/` (`portaal/portaal.js:18`).
- **Gegevens:** `feature_flag` via `GET /api/ik`; op het toestel de caches en wat `dztOffline` bewaart (module Schil).
- **Toets:** `portaal/toets.mjs:125` (het blok `dztOffline` in `dzt-schil.js`).
- **Zekerheid:** `[gecontroleerd]`; `dztOffline` zelf staat in `dzt-schil.js` en hoort bij de module Schil.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dztOffline.pagina` | `portaal/portaal.js:12` |
| `offlineKlaar` | `portaal/portaal.js:16` |
| Het veld `portaal_offline` | `server.mjs:664` |
| De flags | `migraties/1194-portaal-offline.sql:5-7` |
