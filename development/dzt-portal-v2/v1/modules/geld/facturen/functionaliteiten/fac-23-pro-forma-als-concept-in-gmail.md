# FAC-23 Een pro forma als concept in Gmail zetten

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een conceptfactuur de pro-forma-PDF maken en als bijlage in een mailconcept in de eigen Gmail zetten. Er wordt niets vastgelegd als verstuurde factuur.
- **Stand in v1:** aan; zonder gekoppelde Gmail 409 (`facturen.mjs:631-642`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:634`) en een gekoppelde Gmail (`facturen.mjs:635`); de PDF zelf vraagt `factuur.lezen` (`facturen.mjs:209`).
- **Schermen:** knop Pro forma in Gmail op een concept, of Koppel Gmail (`sales/schermen.js:1953`); het venster met onderwerp en tekst in de taal van de klant (`sales/schermen.js:2170-2177`).
- **Routes, functie of taak:** `POST /api/facturen/:id/proformaconcept` (`facturen.mjs:633`) met `conceptPdf(ik, id, true)` (`facturen.mjs:638`).
- **Regels:**
  - Dezelfde keuring van adres, onderwerp en tekst als FAC-22 (`facturen.mjs:636-637`).
  - Alleen van een concept (via `conceptPdf`, `facturen.mjs:213`).
  - Geen rij in `factuur_mail`; alleen audit `factuur.proforma` (uit `conceptPdf`) en `factuur.proformaconcept` (`facturen.mjs:220`, `facturen.mjs:640`).
  - Het antwoord geeft een link naar het concept in Gmail (`facturen.mjs:641`).
- **Gegevens:** leest `factuur`, `factuur_regel`, `klant`, `instelling`; schrijft `audit_event`.
- **Toets:** `toets.mjs:1921-1924` (finance krijgt 403).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/facturen/:id/proformaconcept'` | `facturen.mjs:633` |
| `proformaMailVenster` | `sales/schermen.js:2171` |
