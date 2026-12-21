# Feature: De factuur als PDF, het voorbeeld en de pro forma

> **Status:** gepland
> **Milestone:** [Milestone 5: Facturen](../m05-facturen.md)
> **Module in v1:** [Facturen](../../../../v1/modules/geld/facturen/facturen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md)

## Wat de gebruiker kan

De eigenaar bekijkt een concept als voorbeeld, haalt er een pro forma van op en krijgt bij uitgifte een PDF met de bedrijfsgegevens erop. De bedrijfsgegevens voor de factuur worden in Beheer bijgehouden.

## Vervangt uit v1

- FAC-15 - De PDF en het voorbeeld van een concept
- FAC-16 - Pro forma van een concept
- FAC-17 - De factuur-PDF maken (en de PDF-motor)
- FAC-27 - Bedrijfsgegevens voor de factuur

## Stand in v1

Alles staat aan. De PDF-motor bedient ook de andere PDF's van het portaal.

## Wat anders moet dan in v1

- De afbakening besloot: Facturen gaat mee zoals het is, in het algemene portaal. Besloten is ook dat Facturen een kernmodule is (Losseny, 21 december 2026).
- knelpunt 2: Twee namen voor de klant op de PDF
- knelpunt 5: Een GET schrijft
- knelpunt 6: Bedrijfsgegevens buiten het geldslot
- knelpunt 8: De PDF hangt aan Chrome op een vast Windows-pad
- knelpunt 9: Namen en waarden in de code

## Hangt af van

Het logo en het lettertype uit de offertekit van Offertes (Milestone 11: Sales). Andere modules met een PDF hangen aan dezelfde motor.

## Open vragen

Geen.
