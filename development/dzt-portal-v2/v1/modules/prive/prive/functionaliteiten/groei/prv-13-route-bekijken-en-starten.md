# PRV-13 Groei: de route bekijken en starten

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een persoonlijke groeiroute met fasen (elk met een doel en een plaatje) en stappen. De eerste keer start de eigenaar de route;
  de route krijgt dan het kompas en een vaste beginroute die de eigenaar daarna zelf aanvult, hernoemt of weghaalt. Het scherm toont de coach, het
  kompas, de volgende stap, de gewoontes van vandaag, de rapporten en de fasen.
- **Stand in v1:** achter de flag `cc.groei` (false, `migraties/605-groei.sql:74`); uit = 404 (`groei/routes.mjs:64`).
- **Wie:** de eigenaar.
- **Schermen:** Command `#groei`, `toonGroei` (`app.js:9710-9813`): het startscherm met Start mijn route (`app.js:9719-9723`), daarna de
  route met coach, kompas, rapportkaart en fasen (`app.js:9797-9805`); met `boardTips` ook de kaart met board-tips (`app.js:9800`,
  module Kantoor-motor) en de kaart Leren vandaag (`app.js:9799`, PRV-26). Een stap-id in het adres (`#groei/12`) opent die stap
  (`app.js:9807-9811`).
- **Routes, functie of taak:** `GET /api/groei` (`groei/routes.mjs:97-110`) met `route` (`groei/routes.mjs:67-76`); `POST /api/groei`
  met `{ start }` (`groei/routes.mjs:125-136`). De plaatjes als `/groei/<naam>.svg` (`server.mjs:1208-1209`, `groei/start.mjs:11`).
- **Regels:**
  - Precies één handeling per POST; het antwoord is de hele route (`groei/routes.mjs:112-118`, `groei/routes.mjs:235`).
  - Zonder roadmap is alleen `start` toegestaan, anders 409 "begin met je roadmap" (`groei/routes.mjs:120-121`).
  - Een tweede `start` doet niets (`groei/routes.mjs:126`).
  - De beginroute komt uit `BEGINROUTE` (`groei/start.mjs:15`, inhoud niet overgenomen); elke stap krijgt een nieuwe uuid
    (`groei/routes.mjs:131-133`).
  - Lezen in een alleen-lezen-transactie met de context `groei.owner_id` (`groei/routes.mjs:99-103`, `groei/routes.mjs:65`); de
    afvinkdagen gaan hooguit zeventig dagen terug (`groei/routes.mjs:73-74`).
- **Gegevens:** leest `personal_groei.roadmap`, `fase`, `stap`, `afvink`; `start` schrijft `roadmap`, `fase`, `stap`.
- **Toets:** `groei/toets.mjs:32`, `groei/toets.mjs:169`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/groei'`, `route` | `groei/routes.mjs:97`, `groei/routes.mjs:67` |
| `case 'start'` | `groei/routes.mjs:125` |
| `toonGroei`, `grDoe` | `app.js:9710`, `app.js:9380` |
