# Feature: Een order bijwerken: PO, project en taak

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [orders-en-po](../../../../v1/modules/sales/orders-en-po/orders-en-po.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar leest de offerte voor een PO-koppeling, koppelt een PO met de hand, wijzigt of haalt hem weg, koppelt een project aan een order en voegt vanuit Orders een taak toe.

## Vervangt uit v1

- ORD-08 - Eén offerte lezen voor de PO-koppeling
- ORD-09 - Een PO met de hand koppelen, wijzigen of weghalen
- ORD-10 - Een project aan een order koppelen
- ORD-12 - Een taak toevoegen vanuit Orders

## Stand in v1

Aan, alleen voor de eigenaar.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 10: Agent in twee lagen`
- `knelpunt 15: Geen Idempotency-Key bij een deel van de schrijfroutes`

## Hangt af van

Orderoverzicht; Klanten (de laatste mailgesprekken); Projecten (een taak toevoegen).

## Open vragen

Geen.
