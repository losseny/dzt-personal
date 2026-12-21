# Feature: Akkoord op een offerte met betalingsschema en termijnfacturen

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [offertes](../../../../v1/modules/sales/offertes/offertes.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar zet een offerte op akkoord; daarmee komen er een project, een Care-contract en inkooptaken bij. Per offerte staat een betalingsschema; bij akkoord komen de termijnfacturen.

## Vervangt uit v1

- OFF-19 - Akkoord: project, Care-contract en inkooptaken
- OFF-22 - Betalingsschema per offerte
- OFF-23 - Termijnfacturen bij akkoord

## Stand in v1

Aan; het scherm van het betalingsschema wordt niet getoond. Termijnfacturen kan alleen de eigenaar.

## Wat anders moet dan in v1

- Gaat mee, maar anders, in het algemene portaal (afbakening).
- `` knelpunt 1: Vier kaarten staan achter een `//` ``
- `knelpunt 2: Namen en gegevens in de code`
- `knelpunt 11: Akkoord leunt op het e-mailadres`
- `knelpunt 14: Akkoord en inkooptaken`

## Hangt af van

Projecten (fases en stappen bij akkoord); Care (het contract); Orders en PO (de inkooptaken); Facturen (de termijnfacturen).

## Open vragen

Geen.
