# BEV-09 Een treffer wegzetten (Niet nodig)

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker zet een treffer weg die niet nodig is, bijvoorbeeld omdat het al gedaan is of niet van toepassing is. De rij verdwijnt uit de lijst.
- **Stand in v1:** aan.
- **Wie:** de eigenaar bij elke treffer; het team alleen bij een rij met contract en alleen in de stand `aan` (`beveiliging/bot.mjs:251`).
- **Schermen:** de knop Niet nodig op de kaart, alleen bij de stand `schaduw` of `nieuw` (`werk/scherm.js:1412-1414`).
- **Routes, functie of taak:** `POST /api/beveiliging/:id/nee` (`beveiliging/bot.mjs:294-300`).
- **Regels:**
  - Geen geldig id, geen treffer of geen toegang: 404 (`beveiliging/bot.mjs:249-251`).
  - Alleen in de stand `schaduw` of `nieuw`; anders 409 "er is al een ticket of offerte" (`beveiliging/bot.mjs:296`).
  - De treffer krijgt de stand `nee` (`beveiliging/bot.mjs:297`). Zo'n rij valt uit de lijst (`beveiliging/bot.mjs:260`) en wordt door het matchen niet meer bijgewerkt of verwijderd (`beveiliging/bot.mjs:110`, `beveiliging/bot.mjs:117`).
  - Er is geen route om een weggezette treffer terug te zetten.
  - Audit `beveiliging.nee` zonder inhoud (`beveiliging/bot.mjs:298`).
- **Gegevens:** schrijft `advisory_treffer.stand`, `audit_event`.
- **Toets:** `beveiliging/toets.mjs:338-345`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/beveiliging/:id/nee`, `trefferVoor` | `beveiliging/bot.mjs:294`, `beveiliging/bot.mjs:248` |
| De knop Niet nodig | `werk/scherm.js:1412` |
