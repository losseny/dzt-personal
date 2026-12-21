# ZOE-07 Klant en project met dezelfde naam als één treffer

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bestaat een klant ook als project met dezelfde naam, dan toont het antwoord alleen het project (met de klant ervoor in de titel) en niet ook de klant.
- **Stand in v1:** aan.
- **Wie:** iedereen die de bronnen `klanten` en `projecten` mag zien.
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** het slot van `zoek` (`zoek/zoek.mjs:198-205`). Deel van `GET /api/zoek`.
- **Regels:**
  - De vergelijking is de titel van de klanttreffer tegen de projectnaam van de projecttreffers, zonder verschil in hoofdletters (`zoek/zoek.mjs:201-202`).
  - Alleen de treffers die in dit antwoord staan, tellen mee: het zijn de `items` van beide bronnen (`zoek/zoek.mjs:201-203`).
  - Het aantal van Klanten gaat omlaag met het aantal weggehaalde treffers (`zoek/zoek.mjs:203`).
  - Het hulpveld `project` gaat daarna uit elke projecttreffer (`zoek/zoek.mjs:205`).
  - Is op een module gefilterd, dan zijn de `items` van de andere bron leeg (`zoek/zoek.mjs:194`) en haalt deze stap niets weg. Zie [knelpunten](../../knelpunten.md), punt 4.
  - De kop bij deze stap noemt een klant bij naam (`zoek/zoek.mjs:198`; namen niet overgenomen).
- **Gegevens:** geen eigen lees- of schrijfactie; werkt op het resultaat.
- **Toets:** `zoek/toets.mjs` (regel 121).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Ontdubbelen van klant en project | `zoek/zoek.mjs:199-204` |
| Veld `project` in de query | `zoek/zoek.mjs:86` |
