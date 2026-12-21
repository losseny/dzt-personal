# Feature: Bankafschriften inlezen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar leest een bankafschrift van de bank in, als CAMT.053 of als tekstbestand. Bij het inlezen wordt het saldo per afschrift gecontroleerd en de afrekening van de AMEX-kaart herkend. De transacties van een periode zijn op te vragen.

## Vervangt uit v1

- BNK-01 - Een bankafschrift inlezen
- BNK-02 - De AMEX-afrekening op de bank herkennen
- BNK-06 - Banktransacties van een periode lezen

## Stand in v1

Aan. Het lezen van de transacties van een periode (BNK-06) heeft geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 2: Tekens omgekeerd tussen bank en AMEX
- knelpunt 3: Een niet-sluitend bankafschrift wordt ingelezen
- knelpunt 11: Herkennen op tekst
- knelpunt 13: Een route zonder scherm

## Hangt af van

Geen andere feature; de rechten en het slot voor geld uit het fundament (Milestone 1: Het fundament).

## Open vragen

Geen.
