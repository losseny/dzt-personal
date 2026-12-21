# Feature: Een offerte bewerken en de PDF maken

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [offertes](../../../../v1/modules/sales/offertes/offertes.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie offertes mag schrijven wijzigt een concept, deelt het in in hoofdstukken met een optietabel en maakt een lange offerte met tekeningen. Hij maakt de PDF met de algemene voorwaarden erachter en zet de offerte ter review.

## Vervangt uit v1

- OFF-12 - Een concept wijzigen
- OFF-13 - Hoofdstukken en optietabel
- OFF-14 - De lange offerte en tekeningen
- OFF-15 - De PDF maken met de offertekit
- OFF-16 - Algemene voorwaarden achter de offerte
- OFF-17 - Ter review

## Stand in v1

Aan; de kaart Controle van de offertekit wordt niet getoond. Ter review zetten kan alleen met `tarief.lezen`.

## Wat anders moet dan in v1

- Gaat mee, maar anders, in het algemene portaal (afbakening).
- De PDF komt in v1 uit een apart programma in Python; dat gaat anders (afbakening).
- `` knelpunt 1: Vier kaarten staan achter een `//` ``
- `knelpunt 2: Namen en gegevens in de code`
- `knelpunt 4: Dezelfde regel op meer plekken`
- `knelpunt 10: Eén PDF tegelijk op één machine`

## Hangt af van

Offerte opstellen; Productcatalogus.

## Open vragen

Geen.
