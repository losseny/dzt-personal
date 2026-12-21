# ASS-13 Een gespreksnotitie vastleggen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** aan het eind van een onderwerp legt het gesprek een korte notitie vast: onderwerp, besluiten en vervolg. Dezelfde notitie op dezelfde dag geeft de bestaande terug.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, ook via het agent-account (`scherm/routes.mjs:153`, `server.mjs:380`).
- **Schermen:** geen formulier; de tool `leg_vast` (ASS-38) schrijft, het blok `gesprek` toont (ASS-14).
- **Routes, functie of taak:** `POST /api/gespreknotities` (`scherm/routes.mjs:152-171`).
- **Regels:**
  - Onderwerp tot 200 tekens; `besluiten` en `vervolg` lijsten van hooguit 20 regels van elk tot 500 tekens; lege regels worden overgeslagen; witruimte wordt samengevat; tot twee keer de grens wordt ingekort met een ellips (`scherm/routes.mjs:154-158`, `scherm/kern.mjs:59-63`).
  - Lijkt iets privé (de privéwoorden van de agenda, privésport en het privéspoor van de mail), dan 403 (`scherm/routes.mjs:159`, `scherm/kern.mjs:56`).
  - Dezelfde notitie vandaag nog eens: de bestaande met `bestond: true` (`scherm/routes.mjs:160-164`).
  - "Vandaag" is de dag in Amsterdamse tijd (`scherm/routes.mjs:161-163`).
  - Audit `gesprek.vastgelegd` met alleen het aantal besluiten en vervolgpunten (`scherm/routes.mjs:168`); in het log alleen het id (`scherm/routes.mjs:169`).
  - De runtime mag de tabel niet wijzigen of wissen (`migraties/951-scherm.sql:23-25`).
- **Gegevens:** schrijft `gespreknotitie`; schrijft `audit_event`.
- **Toets:** `scherm/toets.mjs:150` (privé wordt niet vastgelegd).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gespreknotities'`, `regel`, `isPrive` | `scherm/routes.mjs:152`, `scherm/kern.mjs:59`, `scherm/kern.mjs:56` |
| De tabel | `migraties/951-scherm.sql:6-13` |
