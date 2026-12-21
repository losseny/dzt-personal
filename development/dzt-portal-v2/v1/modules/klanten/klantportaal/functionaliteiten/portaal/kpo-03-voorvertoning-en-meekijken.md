# KPO-03 Voorvertoning door de eigenaar en meekijken door het team

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar bekijkt het portaal van elke klant als voorvertoning (`?klant=<id>`). Een teamlid kijkt mee bij de democlant en bij een klant waar hij projectleider is van een lopend project. Bovenaan staat dan "Preview as ... This is what the customer sees."; versturen, reageren, akkoord geven en wachtwoorden tonen doet de voorvertoning niet.
- **Stand in v1:** achter de flag `klantportaal` (`klantportaal/routes.mjs:228`).
- **Wie:** de eigenaar (`cc.eigenaar` en het eigenaarsadres, `klantportaal/routes.mjs:201`); meekijken: `werk.gebruiken`, niet de rollen klant, partner, stagiair, kantoorscherm of marketing, nooit de agent (`klantportaal/routes.mjs:211-213`).
- **Schermen:** `/mijn?klant=<id>` (`klantportaal/scherm.js:7-9`, `klantportaal/scherm.js:757`); de knop Bekijk als klant op de klantkaart in Command (`app.js:9230`); de lijst Customer portals you can view op de aangemelde inlogpagina (`klantportaal/login.mjs:564-566`, `klantportaal/login.html:116`).
- **Routes, functie of taak:** `isEigenaar`, `magKijken` en `klantVan` (`klantportaal/routes.mjs:201`, `klantportaal/routes.mjs:211`, `klantportaal/routes.mjs:231-236`).
- **Regels:** de eigenaar moet een klant kiezen, anders 400 (`klantportaal/routes.mjs:232`). Geld (offertebedragen, facturen en hun PDF) ziet alleen de eigenaar of de klant zelf, niet een meekijker (`klantportaal/routes.mjs:204`, `klantportaal/routes.mjs:270`, `klantportaal/routes.mjs:305`). Ids om te beheren (`offerte_id`, `row_version`) krijgt alleen de eigenaar (`klantportaal/routes.mjs:281-284`). Elke schrijvende route van het portaal eist de rol `klant` en geeft anders 403 (`klantportaal/routes.mjs:468`, `klantportaal/routes.mjs:498`, `klantportaal/routes.mjs:523`, `klantportaal/routes.mjs:541`, `klantportaal/routes.mjs:569`). Het scherm toont in de voorvertoning een melding in plaats van te versturen (`klantportaal/scherm.js:342`, `klantportaal/scherm.js:446`, `klantportaal/scherm.js:738`) en bij logins "Customer only" (`klantportaal/scherm.js:702`). De meekijklijst op de inlogpagina toont hooguit 20 portalen (`klantportaal/login.mjs:565`).
- **Gegevens:** leest `klant` (`demo`), `project` (`leider_id`, `actief`).
- **Toets:** `klantportaal/toets.mjs:260-261` (het team en meekijken), `klantportaal/toets.mjs:317` (meekijken zonder geld).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `isEigenaar`, `ziedGeld`, `magKijken` | `klantportaal/routes.mjs:201`, `klantportaal/routes.mjs:204`, `klantportaal/routes.mjs:211` |
| `voorKlant`, `metKlant` | `klantportaal/scherm.js:8-9` |
