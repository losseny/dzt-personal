# Feature: Inkooporders aan leveranciers

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [orders-en-po](../../../../v1/modules/sales/orders-en-po/orders-en-po.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie met Werk werkt leest de inkooporders van een project, vult het PO-formulier in op een inkooptaak, maakt een inkooporder, trekt hem in en opent de PDF. Dat kan ook via de teamkoppeling.

## Vervangt uit v1

- ORD-27 - De inkooporders van een project lezen
- ORD-28 - Het PO-formulier op een inkooptaak
- ORD-29 - Een inkooporder maken
- ORD-30 - Een inkooporder intrekken
- ORD-31 - De PDF van een inkooporder openen
- ORD-32 - Inkooporders via de teamkoppeling

## Stand in v1

Alles staat achter de flag `werk` (false); in de teamkoppeling staan de tools aan.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Twee soorten "PO" naast elkaar`
- `knelpunt 7: Woordenlijsten als regel`
- `knelpunt 9: Meer schrijvers van dezelfde orderstatus`
- `knelpunt 14: Drive is verplicht voor een inkooporder`
- `knelpunt 15: Geen Idempotency-Key bij een deel van de schrijfroutes`

## Hangt af van

Projecten (de inkooptaak); Projectdocumenten (de PDF en de map in Drive); Facturen (de PDF).

## Open vragen

Geen.
