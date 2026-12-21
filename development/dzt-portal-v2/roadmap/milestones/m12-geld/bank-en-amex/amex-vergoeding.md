# Feature: De vergoeding van het zakelijke AMEX-deel

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar legt de eigen rekening voor de vergoeding vast, maakt een betaalbestand voor het zakelijke deel van een periode en zet een periode op vergoed of haalt dat terug.

## Vervangt uit v1

- BNK-27 - De eigen rekening voor de vergoeding
- BNK-28 - Het betaalbestand voor de vergoeding
- BNK-29 - Een periode op vergoed zetten of terughalen

## Stand in v1

Alles staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 7: Een vergoede periode kan na een nieuwe import veranderen
- knelpunt 16: De begindag schuift niet zolang er één vergoeding is

## Hangt af van

Het betaalbestand en de IBAN-controle van Inkoop (feature Inkoopfacturen betalen, deze milestone).

## Open vragen

Geen.
