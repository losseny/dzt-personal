# Feature: Een AMEX-afschrift inlezen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bank en AMEX](../../../../v1/modules/geld/bank-en-amex/bank-en-amex.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar leest het afschrift van de AMEX-kaart in, als CSV of als PDF. De regels komen in de afschriftperiode die bij de begindag hoort.

## Vervangt uit v1

- BNK-14 - Een AMEX-afschrift inlezen (CSV of PDF)
- BNK-15 - Het AMEX-afschrift als PDF lezen
- BNK-16 - De afschriftperiode en de begindag

## Stand in v1

Alles staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Bank en AMEX gaat mee zoals het is, in het algemene portaal. Alleen voor de eigenaar en finance.
- knelpunt 1: De module ligt verdeeld over modules van de indeling
- knelpunt 7: Een vergoede periode kan na een nieuwe import veranderen
- knelpunt 8: Dubbelherkenning bij een PDF op acht tekens
- knelpunt 9: Vaste kolommen in de PDF-lezer
- knelpunt 10: Namen en vaste waarden in de code
- knelpunt 12: Een recht zonder gebruik
- knelpunt 16: De begindag schuift niet zolang er één vergoeding is

## Hangt af van

Ritten en reiskosten (Milestone 8: Rond de uren): in v1 staan de routes om AMEX in te lezen daar.

## Open vragen

Geen.
