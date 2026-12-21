# Feature: De productcatalogus met prijzen en leveranciers

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [offertes](../../../../v1/modules/sales/offertes/offertes.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie producten mag lezen bekijkt de catalogus; een beheerder voegt producten toe, beheert prijzen, foto en specs. Wie tarieven mag lezen en schrijven ziet de verkoopprijs per product, beheert prijsregels en productrollen en houdt leveranciers en contacten bij.

## Vervangt uit v1

- OFF-30 - De productcatalogus lezen
- OFF-31 - Producten en prijzen beheren
- OFF-32 - Productfoto en specs
- OFF-33 - De verkoopprijs per product berekenen
- OFF-34 - Prijsregels en productrollen
- OFF-35 - Leveranciers en contacten
- OFF-36 - Productcatalogus uit Notion

## Stand in v1

Aan; de catalogus uit Notion staat uit (geen aanroep in de code).

## Wat anders moet dan in v1

- Gaat mee, maar anders, in het algemene portaal (afbakening).
- `knelpunt 2: Namen en gegevens in de code`
- `knelpunt 4: Dezelfde regel op meer plekken`
- `knelpunt 9: Code zonder aanroep`

## Hangt af van

Kantoor (de leveranciers na elke wijziging).

## Open vragen

Of de catalogus uit Notion in v2 nog nodig is, nu er geen aanroep meer is.
