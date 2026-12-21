# Feature: Pijplijn, bord, kanban, forecast en stand

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar ziet de kansen in de pijplijn met tellers als filter en de volgende actie per kans, in een bord in groepen of als kanban per fase. Hij wijzigt een veld in het bord of sleept een kans naar een andere fase. Forecast toont de verwachte sluiting per maand; Stand toont tegels met bron en de trechter.

## Vervangt uit v1

- KNS-03 - Pijplijn: tellers als filter en de volgende actie per kans
- KNS-04 - Het bord: kansen in groepen
- KNS-05 - Een veld van een kans wijzigen in het bord
- KNS-06 - Kanban: de fase wijzigen door te slepen
- KNS-07 - Forecast per maand van verwachte sluiting
- KNS-08 - Stand: tegels met bron en de trechter

## Stand in v1

Alles staat achter de flag `salesapp` (false). Wijzigen in het bord kan alleen de eigenaar.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Drie poorten voor dezelfde kans`
- `knelpunt 3: Dezelfde drempels op meer plekken`
- `knelpunt 7: Idempotentie van het bord leunt op de audit`
- `knelpunt 9: De kanban kent geen Lost`

## Hangt af van

Kansen beheren (de kans zelf); Financiën (het kwartaaldoel en de aanname per fase in Stand); Kantoor (de trechter).

## Open vragen

Geen.
