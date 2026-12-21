# KLA-16 Een klant aanmaken

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuwe klant met naam, eventueel een adres en een eerste contactpersoon.
- **Stand in v1:** aan, zonder flag (`server.mjs:831-838`); de contactpersoon alleen als `crm.postgres` aan staat (via `bewaarContact`, `klanten/crm-schrijf.mjs:89-90`). `[gecontroleerd]`.
- **Wie:** `beheer.stamdata` (`server.mjs:832`).
- **Schermen:** Command, Beheer, Klanten en projecten: veld en knop Klant toevoegen (`app.js:2893-2894`). Via de teamkoppeling `klant_aanmaken` (`urenmcp/mcp.mjs:1412`, `urenmcp/mcp.mjs:448-463`). Nieuwe klant? (KLA-32) maakt een klant met een eigen `INSERT` (`klanten/nieuw.mjs:159`).
- **Routes, functie of taak:** `POST /api/klanten` (`server.mjs:831`), in het gedeelde bestand `server.mjs`.
- **Regels:** naam nodig (`server.mjs:832`); adres hooguit 500 tekens (`server.mjs:833`); contact is een object zonder `id` of `weg` (`server.mjs:834`); de contactpersoon gaat door `bewaarContact` met de keuring van KLA-14 (`server.mjs:836`); audit `klant.aangemaakt` met alleen ids, nooit de naam (`server.mjs:837`). Via de teamkoppeling daarbovenop: hooguit 10 per dag per gebruiker en een weigering als de naam op een bestaande klant lijkt (`urenmcp/mcp.mjs:453-458`).
- **Gegevens:** schrijft `klant`, `klant_contact` of `crm_pagina`, `audit_event`.
- **Toets:** `toets.mjs:353` (rechtenmatrix), `urenmcp/toets.mjs:643-659`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/klanten'` | `server.mjs:831` |
| `klantAanmaken` (teamkoppeling) | `urenmcp/mcp.mjs:448` |
