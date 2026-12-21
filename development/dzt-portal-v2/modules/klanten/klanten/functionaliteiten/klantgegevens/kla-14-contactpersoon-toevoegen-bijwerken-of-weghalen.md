# KLA-14 Contactpersoon toevoegen, bijwerken of weghalen

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een contactpersoon bij een klant zetten (naam, functie, rol, e-mail, telefoon, primair, notities, technisch contact), een bestaande bijwerken of weghalen.
- **Stand in v1:** aan zodra `crm.postgres` aan staat; anders 409 (`klanten/crm-schrijf.mjs:89-90`). `[gecontroleerd]`.
- **Wie:** `deal.schrijven`, nooit het agent-account (`klanten/routes.mjs:407`). Via `POST /api/klanten` ook `beheer.stamdata` (KLA-16).
- **Schermen:** geen invulscherm gevonden in `app.js` of `werk/scherm.js`; het vinkje technisch contact staat in KLA-15. Aangeroepen door de lokale koppeling `contact_opslaan` (`mcp-tools.mjs:268-274`) en door `POST /api/klanten` (`server.mjs:836`).
- **Routes, functie of taak:** `POST /api/klanten/:id/contact` (`klanten/routes.mjs:406-411`), `bewaarContact` (`klanten/crm-schrijf.mjs:108-144`).
- **Regels:** zonder id nieuw, met id bijwerken, met `weg: true` weghalen; weghalen kan alleen met een id (`klanten/crm-schrijf.mjs:107`, `klanten/crm-schrijf.mjs:130`); een nieuwe contactpersoon heeft een naam nodig (`klanten/crm-schrijf.mjs:131`); het id is 32 hex (`klanten/crm-schrijf.mjs:112`, `klanten/crm-schrijf.mjs:121`); alleen een contactpersoon van deze klant, anders 404 (`klanten/crm-schrijf.mjs:113-114`, `klanten/crm-schrijf.mjs:123-124`); velden uit `CONTACT` met dezelfde keuring als KLA-13 (`klanten/crm-schrijf.mjs:28-30`); weghalen zet `weg = true`, er wordt niets verwijderd (`klanten/crm-schrijf.mjs:115`, `klanten/crm-schrijf.mjs:125`, `migraties/1216-crm.sql:7`); met `crm.klanttabel` in `klant_contact`, anders in `crm_pagina` (`klanten/crm-schrijf.mjs:111-128`, `klanten/crm-schrijf.mjs:135-143`); de rij wordt vergrendeld met `FOR UPDATE` (`klanten/crm-schrijf.mjs:113`, `klanten/crm-schrijf.mjs:123`). Audit `klant.contact` of `klant.contact_weg` met alleen het id en de veldnamen (`klanten/crm-schrijf.mjs:117`, `klanten/crm-schrijf.mjs:127`, `klanten/crm-schrijf.mjs:137`, `klanten/crm-schrijf.mjs:142`). Het adres telt daarna mee voor KLA-11 na het wissen van de lezing (`klanten/routes.mjs:409`).
- **Gegevens:** schrijft `klant_contact` of `crm_pagina`, `externe_ref` (nieuw profiel), `audit_event`.
- **Toets:** `klanten/toets.mjs:534-539`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanten/:id/contact'`, `bewaarContact`, `CONTACT` | `klanten/routes.mjs:406`, `klanten/crm-schrijf.mjs:108`, `klanten/crm-schrijf.mjs:28` |
