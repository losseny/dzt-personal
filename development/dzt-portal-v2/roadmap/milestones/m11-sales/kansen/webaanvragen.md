# Feature: Aanvragen van de website

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De aanvragen van het formulier op de website komen vanzelf binnen. De eigenaar pakt een aanvraag op of zet hem op niet relevant. Een beheerder slaat het token voor de website op en draait een losse ronde.

## Vervangt uit v1

- KNS-36 - Aanvragen van de website ophalen
- KNS-37 - Een aanvraag oppakken of op niet relevant zetten
- KNS-38 - Het token voor de website opslaan en een losse ronde draaien

## Stand in v1

De taak staat aan, maar zonder token haalt hij niets op; de weergave staat achter de flag `salesapp` (false). Het token wordt met een script opgeslagen.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 5: Namen en vaste waarden in de code`

## Hangt af van

Inbox (het belletje van een aanvraag); Kansen beheren.

## Open vragen

Geen.
