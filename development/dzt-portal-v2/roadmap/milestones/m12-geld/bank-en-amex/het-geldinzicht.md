# Feature: Het geldinzicht: de schermen Geld en Analyse

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar ziet op het scherm Geld een overzicht van het geld van het bedrijf en op het scherm Analyse de uitgaven per categorie en per maand.

## Vervangt uit v1

- BNK-07 - Geldinzicht lezen
- BNK-11 - Het scherm Geld (Overzicht)
- BNK-12 - Het scherm Analyse

## Stand in v1

Alles staat aan, in de schil Sales onder Geld.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 2: Tekens omgekeerd tussen bank en AMEX
- knelpunt 18: Twee AMEX-totalen per maand
- knelpunt 19: `toonAnalyse` controleert het recht niet zelf

## Hangt af van

Facturen (Milestone 5: Facturen), Inkoop en Care: het scherm Geld leest hun lijsten (`koppelingen.md`).

## Open vragen

Geen.
