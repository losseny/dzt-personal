# Feature: Betalingen van facturen herkennen en koppelen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar krijgt bij bijschrijvingen voorstellen voor de factuur die is betaald en koppelt een bijschrijving aan een factuur. Een sterke match gaat bij de import vanzelf op betaald. Het open bedrag van een factuur rekent creditnota's mee.

## Vervangt uit v1

- BNK-03 - Betalingen herkennen: voorstellen bij bijschrijvingen
- BNK-04 - Een bijschrijving aan een factuur koppelen
- BNK-05 - Een sterke match vanzelf op betaald bij de import
- BNK-13 - Het open bedrag van een factuur (`OPEN_CENT`)

## Stand in v1

Aan. De sterke match vanzelf op betaald werkt met het recht `factuur.betaling`; het open bedrag heeft geen eigen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 4: Koppelen alleen bij het hele bedrag
- knelpunt 5: Betalingsvoorstellen kijken 400 dagen terug, hooguit 500 bijschrijvingen

## Hangt af van

Facturen (Milestone 5: Facturen); het open bedrag wordt ook gebruikt door Orders, Mijn DZT en Financiën.

## Open vragen

Geen.
