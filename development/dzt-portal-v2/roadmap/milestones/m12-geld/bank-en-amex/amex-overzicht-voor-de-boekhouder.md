# Feature: Het AMEX-overzicht voor de boekhouder

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar downloadt per periode een overzicht voor de boekhouder, zet het in de map op Drive of laat het vanzelf per mail naar de boekhouder gaan.

## Vervangt uit v1

- BNK-24 - Het overzicht voor de boekhouder downloaden
- BNK-25 - Het overzicht in de map op Drive zetten
- BNK-26 - Het overzicht vanzelf per mail aan de boekhouder

## Stand in v1

Aan. Op Drive zetten vraagt de toestemming voor Drive; de mail hangt aan een instelling die aan staat, uit is schaduw.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 10: Namen en vaste waarden in de code
- knelpunt 15: De mail kan op `onbekend` blijven staan

## Hangt af van

AMEX-regels per periode indelen (deze module); de Drive-koppeling en de geheimen (Milestone 1: Het fundament); de relay voor de mail.

## Open vragen

Geen.
