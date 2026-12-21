# Feature: Betaling en de boekhouding

> **Status:** gepland
> **Milestone:** [Milestone 5: Facturen](../m05-facturen.md)
> **Module in v1:** [Facturen](../../../../v1/modules/geld/facturen/facturen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md)

## Wat de gebruiker kan

De eigenaar of finance zet een factuur op betaald, ook een uit Harvest, houdt de stand bij Exact bij en haalt een export voor de boekhouding op als CSV.

## Vervangt uit v1

- FAC-19 - De stand bij Exact bijhouden
- FAC-20 - Een factuur op betaald zetten
- FAC-21 - Een Harvest-factuur op betaald zetten
- FAC-26 - Export voor de boekhouding (CSV)

## Stand in v1

Alles staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Facturen gaat mee zoals het is, in het algemene portaal. Besloten is ook dat Facturen een kernmodule is (Losseny, 21 december 2026).
- knelpunt 3: Twee standen voor Exact

## Hangt af van

Het koppelen van bijschrijvingen aan facturen in Bank en AMEX (Milestone 12: Geld); het versturen van verkoopfacturen naar Exact staat in v1 in Inkoop (INK-22, Milestone 12: Geld).

## Open vragen

Hoort het versturen van verkoopfacturen naar Exact (INK-22) in v2 bij deze feature? De ontleding zegt dat het inhoudelijk bij Facturen hoort.
