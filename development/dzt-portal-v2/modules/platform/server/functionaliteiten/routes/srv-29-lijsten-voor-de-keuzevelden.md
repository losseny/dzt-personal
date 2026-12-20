# SRV-29 Lijsten voor de keuzevelden

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één route geeft de stamgegevens die de schermen nodig hebben om te kiezen: klanten, projecten, taken, welke taak bij welk project hoort, de gebruikers en de laatst gebruikte combinaties van project en taak.
- **Stand in v1:** aan.
- **Wie:** iedereen met een account; wat hij terugkrijgt hangt af van rol en recht.
- **Schermen:** Command (`laadLijsten`, `app.js:224`) en de andere schillen; de route staat in de lijsten van de Uren-host, de Werk-hosts en de stagiair (`server.mjs:239`, `server.mjs:250`, `server.mjs:327`).
- **Routes, functie of taak:** `GET /api/lijsten` (`server.mjs:697`), functie `lijsten` (`server.mjs:527-555`).
- **Regels:**
  - De lijst `gebruikers` is alleen gevuld met `uur.alle.lezen` of `beheer.accounts`; per gebruiker ook of Access en Google gekoppeld zijn, het aantal geldige sessies en de modules die uit staan (`server.mjs:533-538`). De modules die de rol geeft komen alleen mee met `beheer.accounts` (`server.mjs:544`).
  - `recent`: de laatste acht combinaties van project en taak van de gebruiker zelf, zonder reisuren die bij een klantuur horen (`server.mjs:539-541`).
  - De rol `stagiair`, of wie `werk.eigen` heeft zonder `werk.gebruiken`, krijgt van klanten, projecten en taken alleen id, naam en actief (en bij een project de klant) (`server.mjs:548-553`).
  - De factuurvelden van een klant komen alleen mee met `beheer.stamdata`, `factuur.lezen` of `offerte.lezen`; anders id, naam, actief, adres en `via_klant_id` (`server.mjs:545-547`, `server.mjs:554`).
  - Alle klanten, projecten en taken komen mee, ook de inactieve (`server.mjs:529-531`).
- **Gegevens:** leest `klant`, `project`, `taak`, `project_taak`, `gebruiker`, `sessie`, `rol_permissie`, `gebruiker_uit`, `uur`.
- **Toets:** `toets.mjs` gebruikt de route op meerdere plekken; een eigen blok is niet gevonden in de kopregels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `lijsten` | `server.mjs:527` |
| `modulesVan`, `MODULES` | `hulp.mjs:61`, `hulp.mjs:44` |
