# Feature: De werkplek DZT Sales met Vandaag, Klaar en het klantdossier

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar opent DZT Sales op een eigen adres of op het portaal en ziet in Vandaag en Klaar wat er vandaag speelt en wat op een klik wacht. Vanuit de werkplek opent hij de klantenlijst van Sales en het klantdossier. Wie `sales.gebruiken` heeft, kan DZT Sales openen en lezen; wie `deal.lezen` heeft met de flag `sales.eigen_pipeline`, leest ook de klantenlijst.

## Vervangt uit v1

- KNS-01 - De Sales-schil op een eigen adres en op het portaal
- KNS-02 - De leesroute van DZT Sales
- KNS-09 - Klaar: wat op een klik van de eigenaar wacht
- KNS-10 - Vandaag in Sales
- KNS-12 - De schakelaars van Sales en Opvolgen zetten op de server
- KNS-22 - De klantenlijst van Sales
- KNS-23 - Het klantdossier in Sales

## Stand in v1

De schil staat achter de flag `salesapp` (false); de klantenlijst en het klantdossier staan aan voor de eigenaar en voor anderen achter `sales.eigen_pipeline` (false). De schakelaars worden met een script op de server gezet.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Drie poorten voor dezelfde kans`
- `knelpunt 5: Namen en vaste waarden in de code`
- `knelpunt 6: Vandaag in Sales leest drie routes die op het Sales-adres niet bestaan`

## Hangt af van

Offertes (open offertes voor Klaar en Vandaag); Orders en PO (het orderoverzicht voor Vandaag); Mail (de conceptstapel voor Klaar); Klanten en Werk (contactpersonen in het klantdossier); Vandaag (Open en de todo's).

## Open vragen

Geen.
