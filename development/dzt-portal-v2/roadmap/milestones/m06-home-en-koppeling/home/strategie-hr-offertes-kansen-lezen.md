# Feature: Strategie, HR, offertes en kansen lezen

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Home](../../../../v1/modules/schil-en-home/home/home.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Wie het recht heeft leest en doorzoekt de strategie, ziet bij HR een map per medewerker en leest offertes en kansen zonder knoppen om te wijzigen.

## Vervangt uit v1

- HOM-55 - Strategie lezen en doorzoeken
- HOM-56 - HR: een map per medewerker
- HOM-57 - Offertes lezen zonder knoppen
- HOM-58 - Kansen lezen zonder knoppen

## Stand in v1

Alles staat aan; het lezen van kansen staat achter de flag `sales.eigen_pipeline`.

## Wat anders moet dan in v1

- De afbakening besloot: de schermen van andere modules die in v1 in Home staan, gaan naar hun eigen module. In v2 hoort Strategie bij de onderdelen van de eigenaar (Milestone 17), HR bij HR en offboarding (Milestone 16) en offertes en kansen bij Sales (Milestone 11).
- Besluit uit de drie portalen: de schermen die alleen van de eigenaar zijn komen in het algemene portaal, afgeschermd met inloggen en rechten.
- knelpunt 1: Eén bestand voor Home en ruim twintig schermen van andere modules
- knelpunt 20: Keuring in de browser is per scherm anders geschreven

## Hangt af van

Sales (Milestone 11), HR en offboarding (Milestone 16), de onderdelen van de eigenaar (Milestone 17).

## Open vragen

Geen.
