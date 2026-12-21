# Feature: Voorstellen van het model voor AMEX-regels

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Voor AMEX-regels die nog open staan doet een taalmodel een voorstel. De eigenaar neemt het over of zegt Nee. Een automaat vraagt op vaste momenten voorstellen voor open regels.

## Vervangt uit v1

- BNK-21 - Een voorstel van het model voor open AMEX-regels
- BNK-22 - Nee op een voorstel
- BNK-23 - De automaat AMEX-voorstel

## Stand in v1

Aan als er een model is. De automaat (BNK-23) heeft geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 10: Namen en vaste waarden in de code
- knelpunt 14: Staat in het geheugen van het proces
- knelpunt 17: De automaat geeft het model elke zes uur open regels

## Hangt af van

AMEX-regels per periode indelen (deze module); de achtergrondtaken en het model (Milestone 1: Het fundament).

## Open vragen

Geen.
