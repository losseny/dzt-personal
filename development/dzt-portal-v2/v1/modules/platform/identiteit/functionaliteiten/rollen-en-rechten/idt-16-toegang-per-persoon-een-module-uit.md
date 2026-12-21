# IDT-16 Toegang per persoon: een module uit

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder zet voor een persoon een module uit. Alle rechten met de voorvoegsels van die module vallen dan voor die persoon weg. Aanzetten boven de rol kan niet.
- **Stand in v1:** aan (`server.mjs:789-797`).
- **Wie:** `beheer.accounts`; het account van de eigenaar alleen door de eigenaar zelf (`server.mjs:404`).
- **Schermen:** Command, Accounts, het venster van een account, de vinkjes onder Toegang (`app.js:2937`, `app.js:2942`, `app.js:2950`).
- **Routes, functie of taak:** `POST /api/gebruikers/:id/toegang` (`server.mjs:789-797`); `rechtenNa` en `modulesVan` (`hulp.mjs:59`, `hulp.mjs:61`).
- **Regels:** `uit` is een lijst met sleutels uit `MODULES`; een onbekende sleutel geeft 400 (`server.mjs:791`). De modules zijn `mail`, `uren`, `ritten`, `offertes`, `facturen`, `geld`, `tarieven`, `notities`, `cc`, `werk` en `sales`, elk met een of meer voorvoegsels van permissies (`hulp.mjs:44-57`). Beheer staat er niet tussen (`hulp.mjs:42`). De route vervangt de hele lijst van die persoon (`server.mjs:793-794`) en legt vast wie het zette (`server.mjs:794`). Audit `gebruiker.toegang` met de lijst (`server.mjs:795`). De rechten worden bij elke aanvraag opnieuw berekend, dus de wijziging geldt bij de volgende aanvraag (`server.mjs:520-524`). Het scherm toont alleen de modules die de rol geeft (`server.mjs:544`, `hulp.mjs:61`).
- **Gegevens:** schrijft `gebruiker_uit`, `audit_event`; leest `gebruiker`.
- **Toets:** `toets.mjs:2185-2197`; `toets.mjs:1597-1603`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gebruikers/:id/toegang'` | `server.mjs:789` |
| `MODULES`, `rechtenNa`, `modulesVan` | `hulp.mjs:44`, `hulp.mjs:59`, `hulp.mjs:61` |
| `gebruiker_uit` | `migraties/018-toegang-per-persoon.sql:4` |
