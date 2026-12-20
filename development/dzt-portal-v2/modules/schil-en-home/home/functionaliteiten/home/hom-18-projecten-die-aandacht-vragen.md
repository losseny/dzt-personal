# HOM-18 Projecten die aandacht vragen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een paneel met projecten in rood of oranje; elke rij opent het project.
- **Stand in v1:** aan (`portaal/portaal.js:196-207`, `portaal/portaal.js:370`). `[gecontroleerd]`.
- **Wie:** Wie `werk.gebruiken` heeft en niet de rol stagiair, partner of marketing (`portaal/portaal.js:370`).
- **Schermen:** Home, alle skins.
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/projectaandacht` (`portaal/portaal.js:201`).
- **Regels:** Zonder projecten of bij een fout staat er niets (`portaal/portaal.js:201-202`). Het aantal in de kop is het veld `totaal` van de route (`portaal/portaal.js:203`). Welke projecten de route geeft staat in de module Werk.
- **Gegevens:** Leest via de route van de module Werk; schrijft niets.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`; `werk/projectauto.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `aandachtBlok` | `portaal/portaal.js:199` |
