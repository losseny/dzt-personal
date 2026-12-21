# HOM-19 Het eerstvolgende project in uitvoering

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Eén regel bovenaan Home met het eerstvolgende project in uitvoering en de zin van de standregel.
- **Stand in v1:** aan (`portaal/portaal.js:232-245`). `[gecontroleerd]`.
- **Wie:** Wie `werk.gebruiken` heeft en niet de rol stagiair, partner of marketing (`portaal/portaal.js:237`).
- **Schermen:** Home, alle skins (`portaal/portaal.js:732`, `portaal/portaal.js:781`, `portaal/portaal.js:794`).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/werkprojecten?filter=lopend` (`portaal/portaal.js:238`).
- **Regels:** Met `cc.eigenaar` tellen alle lopende projecten; anders alleen waar de gebruiker leider of uitvoerder is of bij naam in de stappen staat (`portaal/portaal.js:239`). Alleen projecten met een aantal dagen van nul of meer in de standregel; het kleinste aantal wint (`portaal/portaal.js:240-241`). De kleur volgt de standregel: rood of oranje (`portaal/portaal.js:242`). Niets gevonden of een fout: geen regel (`portaal/portaal.js:243`).
- **Gegevens:** Leest via de route van de module Werk; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgendeWedstrijd` | `portaal/portaal.js:235` |
