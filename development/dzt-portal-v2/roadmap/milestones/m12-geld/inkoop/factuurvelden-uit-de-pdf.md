# Feature: Factuurvelden uit de PDF lezen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Inkoop](../../../../v1/modules/geld/inkoop/inkoop.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De factuurvelden worden zonder AI uit de PDF van de factuur gelezen, vanzelf in de ronde of op een klik. De eigenaar opent de bijlage van de factuur.

## Vervangt uit v1

- INK-05 - Factuurvelden uit de PDF lezen in de ronde
- INK-06 - Lees uit PDF op een klik
- INK-20 - De bijlage openen

## Stand in v1

Lees uit PDF op een klik en de bijlage staan aan; het lezen in de ronde hangt aan de sleutel `inkoopfactuur` (begin schaduw).

## Wat anders moet dan in v1

- De afbakening besloot: Inkoop gaat mee zoals het is, in het algemene portaal.
- knelpunt 2: De bijlage alleen voor rijen uit de weging
- knelpunt 3: Twee Gmail-koppelingen
- knelpunt 11: Namen en waarden in de code

## Hangt af van

Inkoopfacturen uit de mail binnenhalen (deze module); het lezen van tekst uit een PDF van Orders en PO (Milestone 11: Sales).

## Open vragen

Geen.
