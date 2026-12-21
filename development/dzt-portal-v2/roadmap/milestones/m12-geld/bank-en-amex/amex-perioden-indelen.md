# Feature: AMEX-regels per periode indelen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar ziet alle AMEX-perioden op een rij, opent een periode en deelt per regel in of die zakelijk of privé is. Vaste regels delen een deel vanzelf in. Dit gebeurt op het scherm AMEX.

## Vervangt uit v1

- BNK-17 - Een AMEX-periode bekijken
- BNK-18 - Alle AMEX-perioden op een rij
- BNK-19 - Een AMEX-regel indelen
- BNK-20 - AMEX-regels vanzelf indelen
- BNK-30 - Het scherm AMEX

## Stand in v1

Aan. Het vanzelf indelen (BNK-20) heeft geen eigen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 1: De module ligt verdeeld over modules van de indeling
- knelpunt 10: Namen en vaste waarden in de code
- knelpunt 11: Herkennen op tekst

## Hangt af van

Een AMEX-afschrift inlezen (deze module); de agenda en de uren van de eigenaar (Milestone 3: Uren); reizen en bonnen (Milestone 8: Rond de uren).

## Open vragen

Geen.
