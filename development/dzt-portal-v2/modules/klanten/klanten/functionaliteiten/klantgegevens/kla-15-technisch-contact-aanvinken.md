# KLA-15 Technisch contact aanvinken

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een contactpersoon op de klantkaart van het portaal aanvinken dat hij technisch contact is: de ontvanger van de mail van de securitybot.
- **Stand in v1:** aan zodra `crm.postgres` aan staat (via `bewaarContact`, `klanten/crm-schrijf.mjs:89-90`). `[gecontroleerd]`.
- **Wie:** `deal.schrijven`, nooit het agent-account (`klanten/routes.mjs:400`); het vinkje verschijnt alleen met `contact_schrijven` (`klanten/team.mjs:183`, `werk/scherm.js:800`).
- **Schermen:** portaal `/werk#klant/<id>`, blok Contact (`werk/scherm.js:799-806`).
- **Routes, functie of taak:** `POST /api/werkklant/:id/technisch` (`klanten/routes.mjs:398-405`).
- **Regels:** `aan` is een boolean en `contact` een tekst, anders 400 (`klanten/routes.mjs:401`); daarna `bewaarContact` met `{ id, technisch }` (`klanten/routes.mjs:402`) en dezelfde regels als KLA-14; de lezing van KLA-10 wordt gewist (`klanten/routes.mjs:403`). Bij een fout zet het scherm het vinkje terug (`werk/scherm.js:803`).
- **Gegevens:** schrijft `klant_contact` of `crm_pagina`, `audit_event`.
- **Toets:** `beveiliging/toets.mjs:231-232`.
- **Zekerheid:** `[gecontroleerd]`. Hoe de securitybot het veld leest, staat in de module Beveiliging (niet gelezen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkklant/:id/technisch'` | `klanten/routes.mjs:399` |
| `technisch` (scherm) | `werk/scherm.js:800` |
