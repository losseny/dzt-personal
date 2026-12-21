# Feature: Het orderoverzicht

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [orders-en-po](../../../../v1/modules/sales/orders-en-po/orders-en-po.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar ziet per order de afgeleide status, de keten van acht stappen, de signalen onder Let op, de lopende offertes, de facturen van DZT en Harvest en PO's zonder order. Het scherm Orders toont dit; DZT Regels en de lokale MCP lezen dezelfde orders.

## Vervangt uit v1

- ORD-01 - Het orderoverzicht lezen
- ORD-02 - De afgeleide orderstatus
- ORD-03 - De keten van acht stappen
- ORD-04 - Signalen: Let op
- ORD-05 - Lopende offertes in het overzicht
- ORD-06 - Facturen bij een order: DZT en Harvest
- ORD-07 - PO zonder order
- ORD-11 - Het scherm Orders
- ORD-13 - Orders voor DZT Regels
- ORD-14 - Orders via de lokale MCP

## Stand in v1

Aan, alleen voor de eigenaar; het scherm staat op `/sales#orders` en wordt in Command doorgestuurd. De facturen van Harvest komen uit het archief; de lokale MCP werkt alleen lokaal.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Twee soorten "PO" naast elkaar`
- `knelpunt 2: Geen ordertabel: alles bij elk lezen`
- `knelpunt 8: De audit als geheugen`
- `knelpunt 10: Agent in twee lagen`
- `knelpunt 11: Harvest-signalen hangen aan de lezer`
- `knelpunt 12: Bekende open punten in het commentaar`
- `knelpunt 18: De inkoop uit Linear staat in het geheugen van het proces`

## Hangt af van

Offertes; Facturen; Werk (taken die wachten); Regels en ketens (`order_blokkade`).

## Open vragen

Geen.
