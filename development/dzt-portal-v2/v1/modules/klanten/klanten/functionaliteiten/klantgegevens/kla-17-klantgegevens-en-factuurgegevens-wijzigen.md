# KLA-17 Klantgegevens en factuurgegevens wijzigen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naam, actief of gearchiveerd, de integrator (loopt via) en de factuurgegevens van een klant wijzigen: juridische naam, factuuradres, factuurmail, btw-nummer, KvK, btw-behandeling, betaaltermijn, betalingsschema en taal.
- **Stand in v1:** aan, zonder flag (`server.mjs:840-875`). `[gecontroleerd]`.
- **Wie:** `beheer.stamdata` (`server.mjs:841`).
- **Schermen:** Command: het venster Factuurgegevens (`klantFactuurVenster`, `app.js:2588-2620`), geopend vanuit Beheer (`app.js:2888`) en Gegevens wijzigen op het profiel (`app.js:8957`); Archiveer en Terug in Beheer (`app.js:2889`); de overstappunten factuuradres en btw-nummer (`app.js:2544-2549`).
- **Routes, functie of taak:** `PUT /api/klanten/:id` (`server.mjs:840`), in het gedeelde bestand `server.mjs`.
- **Regels:** naam niet leeg, actief een boolean (`server.mjs:842`); factuuradres tot 500, btw-nummer tot 30, KvK tot 20, juridische naam tot 200, factuurmail tot 300 tekens (`server.mjs:844-845`); factuurmail een geldig adres, hooguit vijf (`server.mjs:846`); juridische naam minstens 2 tekens (`server.mjs:847`); btw `nl`, `verlegd_eu` of `export`; taal `nl` of `en`; betaaltermijn 0 tot 120 dagen (`server.mjs:848-850`); het betalingsschema als tekst, leeg is de standaard (`server.mjs:851-853`); de integrator is een andere klant die zelf niet via een ander loopt; via een klant met eindklanten kan niets lopen (`server.mjs:854-861`, `migraties/027-klant-via.sql:5`); een leeg veld wist (`server.mjs:862`); 404 als de klant niet bestaat (`server.mjs:872`). Audit `klant.gewijzigd` met naam, actief, integrator en de namen van de gewijzigde factuurvelden (`server.mjs:873`).
- **Gegevens:** schrijft `klant` (kolommen uit `migraties/001-basis.sql:16-24`, `migraties/011-facturen.sql:11`, `migraties/026-klant-taal.sql:3`, `migraties/1013-termijnen-en-verwijderen.sql:9`, `migraties/1284-juridische-naam.sql:5`, `migraties/1334-klant-factuur-email.sql:3`), `audit_event`.
- **Toets:** `klanten/toets.mjs:318` (loopt via, één niveau), `toets.mjs:653-659`, `toets.mjs:903-906`, `toets.mjs:1944-1945` (factuurgegevens, taal, factuurmail).
- **Zekerheid:** `[gecontroleerd]`. Facturen heeft een eigen weg voor factuurgegevens met het geldrecht (`facturen.mjs:380`); niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/klanten/:id'` | `server.mjs:840` |
| `klantFactuurVenster` | `app.js:2588` |
