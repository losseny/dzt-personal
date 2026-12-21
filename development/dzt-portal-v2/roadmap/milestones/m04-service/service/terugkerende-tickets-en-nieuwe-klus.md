# Feature: Terugkerende tickets en een nieuwe klus uit een template

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Een beheerder legt terugkerende tickets vast; een ronde maakt ze op tijd aan. De eigenaar maakt op de klantpagina een nieuwe klus uit een taaktemplate van de kennisbank: één ticket met de stappen als afvinklijst.

## Vervangt uit v1

- SVC-22 - Nieuwe klus uit een taaktemplate
- SVC-23 - Terugkerende tickets beheren
- SVC-24 - Terugkerende tickets: de ronde

## Stand in v1

Nieuwe klus staat aan, alleen voor de eigenaar. Terugkerende tickets lezen achter `werk`, schrijven ook achter `werk.schrijver`; de ronde staat in de schaduw.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- knelpunt 14: Nieuwe klus heeft nog een weg naar Linear

## Hangt af van

Tickets maken en afhandelen (deze module) en de kennisbank (Learning, milestone 16).

## Open vragen

Welke rol in v2 mag een nieuwe klus maken; in v1 alleen de eigenaar.
