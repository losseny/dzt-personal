# Feature: Kansen buiten DZT Sales en de import uit Notion

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie kansen mag lezen ziet de kansen ook op het portaal en in Werk, buiten DZT Sales. Andere modules lezen de kansen via een eigen lezer. De eigenaar haalt de oude Pipeline uit Notion met de hand op.

## Vervangt uit v1

- KNS-24 - Kansen lezen buiten DZT Sales: het portaal en Werk
- KNS-25 - De import van de Notion-Pipeline
- KNS-30 - De lezer van de kansen voor andere modules

## Stand in v1

Op het portaal achter de flag `sales.eigen_pipeline` (false); in Werk aan. De lezer voor andere modules staat aan zonder eigen route; de import draait als script met de hand.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 4: Notion in teksten en namen terwijl de bron de database is`

## Hangt af van

Kansen beheren; Werk; Financiën (de lezer `pipeline`); de Team-MCP (de tool `ticket_naar_sales`).

## Open vragen

Of de import uit Notion in v2 nog nodig is, nu de kansen sinds 15 november 2026 in de database staan.
