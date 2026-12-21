# KLA-06 Projectstand per locatie op het profiel

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per locatie de fase, de open taken, de projectleider, de streefdatum en de blokkades uit het projectenportaal, als spelerskaart met een fasebalk.
- **Stand in v1:** achter de flag `werk` (`klanten/routes.mjs:312`, `werk/spiegel.mjs:19`); de beginwaarde in de migratie is false (`inventaris/vlaggen.md`, rij `werk`, `migraties/1020-werk.sql`). `[gecontroleerd]` voor de code; de stand in productie is `[onbekend]`.
- **Wie:** `werk.gebruiken`, nooit het agent-account (`klanten/routes.mjs:312`).
- **Schermen:** Command `#klant/<id>`, `speler` op de kaart van de locatie (`app.js:9055-9067`, `app.js:9078`) en het getal Open taken in de kop (`app.js:9119`, `app.js:9132`).
- **Routes, functie of taak:** onderdeel van `GET /api/klanten/:id`; `projectStanden` uit de module Projecten (`werk/projecten.mjs:75`, aangeroepen op `klanten/routes.mjs:313`).
- **Regels:** alleen lezen; een project dat niet in het portaal staat krijgt niets (`klanten/routes.mjs:307-309`); een fout in de werktabellen laat het profiel staan met `rechten.werk = null` en alleen een code in het log (`klanten/routes.mjs:314`); de dag in Amsterdamse tijd (`klanten/routes.mjs:313`).
- **Gegevens:** leest via `projectStanden` de tabellen van Projecten (niet gelezen).
- **Toets:** geen toets gevonden in `klanten/toets.mjs` op dit onderdeel.
- **Zekerheid:** `[gecontroleerd]` voor dit deel; wat `projectStanden` teruggeeft is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `z.werk`, `projectStanden` | `klanten/routes.mjs:312`, `werk/projecten.mjs:75` |
| `speler` | `app.js:9055` |
