# CHT-21 De eigen modus zetten

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met één tik je eigen modus zetten: Focus, In gesprek, Onderweg of Afwezig; hij loopt vanzelf af. Beschikbaar haalt hem weg.
- **Stand in v1:** achter de flag `teambord` (false), via `bordAan`.
- **Wie:** wie het bord heeft, alleen voor zichzelf (`teambord/routes.mjs:201`, `teambord/routes.mjs:206-208`).
- **Schermen:** de kaart Jouw modus op `portaal#team` met vijf knoppen (`portaal/portaal.js:1437-1442`, `portaal/portaal.js:1444-1445`).
- **Routes, functie of taak:** `POST /api/teambord` met `{ modus, min? }` (`teambord/routes.mjs:199-210`).
- **Regels:**
  - Alleen de velden `modus` en `min`, anders 400 (`teambord/routes.mjs:202-203`).
  - `modus` uit `MODI`: `beschikbaar`, `focus`, `gesprek`, `onderweg`, `afwezig` (`teambord/routes.mjs:28`, `teambord/routes.mjs:204`).
  - `min` een geheel getal van 15 tot 600, standaard `STANDAARD_MIN` (90) (`teambord/routes.mjs:29`, `teambord/routes.mjs:202`, `teambord/routes.mjs:205`). Het scherm stuurt geen `min` (`portaal/portaal.js:1440`).
  - `beschikbaar` wist de rij; elke andere keuze overschrijft de ene rij per persoon met `van` nu, `tot` nu plus `min`, `bron` `zelf` en een lege lijst `dringend` (`teambord/routes.mjs:206-208`). Geen geschiedenis (`migraties/1380-teambord-modus.sql:3`).
  - Geen audit; het antwoord is de eigen modus van nu (`teambord/routes.mjs:209`).
  - Het scherm laadt na een keuze de hele pagina opnieuw (`portaal/portaal.js:1440`).
  - Afwezig telt ook voor de supportdienst: de vervanger krijgt dan de escalatie (`werk/escalatie.mjs:75-80`, module Werk).
- **Gegevens:** schrijft en wist `teambord_modus`.
- **Toets:** `teambord/toets.mjs:85` (één tik, 90 minuten, overschrijft, Beschikbaar haalt weg).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/teambord'`, `MODI`, `STANDAARD_MIN` | `teambord/routes.mjs:200`, `teambord/routes.mjs:28-29` |
| De knoppen | `portaal/portaal.js:1438` |
