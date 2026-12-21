# KLA-13 Klantprofiel bijwerken

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** velden van het profiel van een klant wijzigen: domeinen, website, telefoon, e-mail, type, tier, sector, omschrijving, notities, lopende issues, locatie, primair contact en LinkedIn. Een leeg veld wist het. Een klant zonder profiel krijgt er een bij de eerste wijziging.
- **Stand in v1:** aan zodra `crm.postgres` aan staat; zonder die flag 409 (`klanten/crm-schrijf.mjs:89-90`, beginwaarde false in `migraties/1216-crm.sql:21-23`). `[gecontroleerd]`.
- **Wie:** `deal.schrijven`, nooit het agent-account (`klanten/routes.mjs:393`).
- **Schermen:** geen invulscherm gevonden in `app.js` of `werk/scherm.js`. Aangeroepen door de lokale koppeling `klant_bijwerken` (`mcp-tools.mjs:257-266`) en door Maak klant (KLA-32, `klanten/nieuw.mjs:163`).
- **Routes, functie of taak:** `POST /api/klanten/:id/profiel` (`klanten/routes.mjs:392-397`), `bewaarProfiel` (`klanten/crm-schrijf.mjs:97-105`).
- **Regels:** alleen velden uit `PROFIEL`; een onbekend veld of niets te doen geeft 400 (`klanten/crm-schrijf.mjs:25-27`, `klanten/crm-schrijf.mjs:63-69`); de keuring per vorm (`klanten/crm-schrijf.mjs:33-60`): domeinen hooguit 20 en nooit een algemeen of het eigen domein (`klanten/crm-schrijf.mjs:45-51`), tier niet Care (KLA-12), url met http of https tot 300 tekens, mailadres tot 200 tekens, telefoon van 6 tot 40 tekens uit een vaste tekenset, sector hooguit 10 namen zonder komma, tekst tot 2000 tekens (`klanten/crm-schrijf.mjs:35-38`, `klanten/crm-schrijf.mjs:54-58`); 404 als de klant niet bestaat (`klanten/crm-schrijf.mjs:91-92`); zonder koppeling een nieuw profiel met segment "Klant of partner" en een rij in `externe_ref` (`klanten/crm-schrijf.mjs:79-86`); met `crm.klanttabel` in `klant.profiel`, anders in `crm_pagina` (`klanten/crm-schrijf.mjs:101-102`); een gekoppeld profiel dat niet in `crm_pagina` staat geeft 409 (`klanten/crm-schrijf.mjs:76`). Audit `klant.profiel` met alleen de veldnamen (`klanten/crm-schrijf.mjs:103`). Daarna wordt de lezing van KLA-10 gewist (`klanten/routes.mjs:395`).
- **Gegevens:** schrijft `klant.profiel` of `crm_pagina`, `externe_ref`, `audit_event`.
- **Toets:** `klanten/toets.mjs:526-532`, `klanten/toets-crm.mjs:87`, `klanten/toets-crm.mjs:92`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanten/:id/profiel'`, `bewaarProfiel`, `keurWaarde`, `PROFIEL` | `klanten/routes.mjs:392`, `klanten/crm-schrijf.mjs:97`, `klanten/crm-schrijf.mjs:33`, `klanten/crm-schrijf.mjs:25` |
