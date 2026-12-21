# Feature: Bestaande offertes importeren

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [offertes](../../../../v1/modules/sales/offertes/offertes.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie offertes mag schrijven importeert een offerte uit een PDF of uit een Harvest-estimate. Hij ziet eerst een voorbeeld, legt de import vast met een automatische koppeling, wijzigt die koppeling of maakt de import bewerkbaar. Een beheerder voegt twee imports samen tot versies met een script.

## Vervangt uit v1

- OFF-25 - Import: het voorbeeld uit de PDF
- OFF-26 - Import vastleggen en automatisch koppelen
- OFF-27 - Importeren uit een Harvest-estimate
- OFF-28 - De koppeling van een import wijzigen
- OFF-29 - Een import bewerkbaar maken
- OFF-40 - Twee imports samenvoegen tot versies (beheerscript)

## Stand in v1

Aan; het samenvoegen is een los script zonder route of taak.

## Wat anders moet dan in v1

- Gaat mee, maar anders, in het algemene portaal (afbakening).
- `knelpunt 7: De import hangt aan de opmaak van de kit`
- `knelpunt 8: Harvest: alleen de eerste btw`
- `knelpunt 9: Code zonder aanroep`
- `knelpunt 13: De klantkeuze in de import is de eerste regel`
- `knelpunt 15: De HTML van een import komt van de gebruiker`
- `knelpunt 16: Het samenvoegscript werkt buiten de route en de rechten om`

## Hangt af van

Klanten (klantvoorstellen); Kansen; Orders en PO (het lezen van een Harvest-estimate en van de PDF).

## Open vragen

Geen.
