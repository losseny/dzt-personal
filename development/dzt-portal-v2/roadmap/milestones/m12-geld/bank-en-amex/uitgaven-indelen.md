# Feature: Uitgaven indelen in categorieën

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar deelt uitgaven per tegenpartij in een categorie in. Een gekozen categorie wordt onthouden en vanzelf toegepast op nieuwe transacties van dezelfde tegenpartij.

## Vervangt uit v1

- BNK-08 - Categorieën lezen
- BNK-09 - Uitgaven indelen per tegenpartij
- BNK-10 - Onthouden categorieën vanzelf toepassen

## Stand in v1

Aan. Het vanzelf toepassen (BNK-10) heeft geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 6: Onthouden categorieën gelden ook voor privé
- knelpunt 11: Herkennen op tekst

## Hangt af van

Bankafschriften inlezen (deze module).

## Open vragen

Geen.
