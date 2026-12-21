# Feature: Een kans aanmaken, bijhouden en afronden

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Wie kansen mag lezen zoekt en filtert de kansen en opent er een met historie, brongegevens en de compleetheid van een open kans. Wie kansen mag schrijven maakt een kans aan, wijzigt de kerngegevens en het dossier, legt een contactmoment vast, plant een vervolgactie en vinkt die af en schrijft een notitie. De eigenaar mag alles; anderen hebben `deal.lezen` of `deal.schrijven` nodig met de flag `sales.eigen_pipeline`.

## Vervangt uit v1

- KNS-13 - Kansen zoeken en filteren
- KNS-14 - Een kans openen
- KNS-15 - Een kans aanmaken
- KNS-16 - Een kans wijzigen: kerngegevens en dossier
- KNS-17 - Een contactmoment vastleggen
- KNS-18 - Een vervolgactie plannen en afvinken
- KNS-19 - Een notitie bij een kans
- KNS-20 - Historie en brongegevens van een kans
- KNS-21 - Compleetheid van een open kans

## Stand in v1

Aan voor de eigenaar; voor anderen achter de flag `sales.eigen_pipeline` (false). De compleetheid bestaat alleen in het scherm.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Drie poorten voor dezelfde kans`
- `knelpunt 2: Twee regels voor dezelfde vervolgactie`
- `knelpunt 10: De notitie is niet idempotent`
- `knelpunt 11: Velden zonder plek in het scherm`
- `knelpunt 12: Kolommen zonder gebruik in de gelezen code`
- `knelpunt 13: Twee tellingen van "laatste contact"`

## Hangt af van

Klanten (de klant van een kans); Offertes (de offertes in het detail van een kans).

## Open vragen

Geen.
