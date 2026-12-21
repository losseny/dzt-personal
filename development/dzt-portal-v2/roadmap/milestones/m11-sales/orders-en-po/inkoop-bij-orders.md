# Feature: Inkooptaken en inkoopstatus bij een order

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [orders-en-po](../../../../v1/modules/sales/orders-en-po/orders-en-po.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Bij akkoord op een offerte komen de inkooptaken vanzelf; de eigenaar kan ze ook met een knop maken. De inkoopstatus gaat vanzelf verder bij bestellen of bij een orderbevestiging; de eigenaar kan een automatische inkoopstatus ongedaan maken.

## Vervangt uit v1

- ORD-15 - Inkooptaken vanzelf bij akkoord
- ORD-16 - Maak inkooptaken met de knop
- ORD-17 - Inkoopstatus vanzelf bij bestellen
- ORD-18 - Inkoopstatus vanzelf bij een orderbevestiging
- ORD-19 - Een automatische inkoopstatus ongedaan maken

## Stand in v1

Inkooptaken staan aan; de automatische inkoopstatus draait in de schaduw (beleid `orders.inkoopstatus`), dus Ongedaan heeft pas effect als het beleid aan staat.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 6: Leveranciers herkennen op tekst`
- `knelpunt 7: Woordenlijsten als regel`
- `knelpunt 8: De audit als geheugen`
- `knelpunt 9: Meer schrijvers van dezelfde orderstatus`
- `knelpunt 12: Bekende open punten in het commentaar`
- `knelpunt 16: Een inkooptaak die is weggehaald, komt niet terug`

## Hangt af van

Offertes (het akkoord); Mail (Zet in Gmail en de actieronde); Kantoor (de leveranciers).

## Open vragen

Geen.
