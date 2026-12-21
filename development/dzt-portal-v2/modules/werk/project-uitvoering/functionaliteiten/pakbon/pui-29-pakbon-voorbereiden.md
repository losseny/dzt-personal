# PUI-29 De pakbon van een project voorbereiden

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de pagina van een project zet de regels klaar uit de offertes met akkoord (de inkoopartikelen, zonder prijzen), met het laatste afleveradres en de pakbonnen van dat project.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` leest; het formulier Nieuwe pakbon ziet alleen de eigenaar (`pakbon/scherm.js:74`).
- **Schermen:** knop Pakbon op de projectpagina, niet voor een partner (`werk/scherm.js:2209`); pagina `/pakbon#<project>` met regels (aantal, artikel, omschrijving, serienummers), + Regel, Weg met Ongedaan, datum, taal, afleveradres en opmerking (`pakbon/scherm.js:37-83`).
- **Routes, functie of taak:** `GET /api/pakbonnen/:id` (`pakbon/pakbon.mjs:104-112`); `voorstelUit` (`pakbon/pakbon.mjs:34-48`).
- **Regels:**
  - Het voorstel komt uit `inkoopArtikelen` van elke offerte met status `akkoord` op het project; hetzelfde artikel telt op; een offerte die niet te lezen is geeft geen voorstel (`pakbon/pakbon.mjs:34-47`, `pakbon/pakbon.mjs:108`).
  - Een bedrag in de omschrijving gaat eruit (`zonderBedrag`), hooguit 300 tekens (`pakbon/pakbon.mjs:40`).
  - Het laatste afleveradres van het project staat klaar; de taal is die van de klant, anders `nl` (`pakbon/pakbon.mjs:109-110`).
- **Gegevens:** leest `offerte`, `pakbon`, `project`, `klant`.
- **Toets:** `pakbon/toets.mjs:9-25` (puur), `pakbon/toets.mjs:64`.
- **Zekerheid:** `[gecontroleerd]`; `inkoopArtikelen` (`orders/inkooptaken.mjs`) niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/pakbonnen/:id'`, `voorstelUit`, `projectVan` | `pakbon/pakbon.mjs:104`, `pakbon/pakbon.mjs:34`, `pakbon/pakbon.mjs:91` |
| `project` (scherm) | `pakbon/scherm.js:37` |
